"""Replay all recorded markets of soccer matches with simulated resting orders.   Results: data/replay/<name>/<match>.parquet

  python -m sim.replay WHAT [fresh|old] [workers] [part/parts]

  python -m sim.replay quotes            best prices per match for model.panel, fresh matches only (data/external/quotes_fresh)
  python -m sim.replay blind fresh       always quote both sides (step 1 of the confirmation plan)
  python -m sim.replay flow old|fresh    blind fills with order-flow features, training data for the bad-fill detector
  python -m sim.replay engine old|fresh  model engine, all VARIANTS (step 2)
"""
from __future__ import annotations

import bisect
import sys
import time
from multiprocessing import get_context

import duckdb
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

from common.config import ROOT, background, load
from model.live import live_fair
from model.shape import Shape
from model.soccer import parse_slug

from .flow import FEATURES, busy, flow_at
from .maker import simulate

duckdb.execute("set enable_progress_bar=false")
LIVE_S, SIZE, STEP = 115 * 60, 50, 2.0
H = (1, 10, 60, 300, 900, 1800)
FRESH = "(ts < 1797638400000 or (ts > 1798139100000 and g like '%2026-12-24'))"       # up to 18 Dec, and after 19:05 UTC on 24 Dec
OLD = "not " + FRESH
# name: need, keep, latency, front of queue, position limit in shares
VARIANTS = {
    "n0.5 k0.5": (.005, .005, .1, False, 250), "n0.5 k0.2": (.005, .002, .1, False, 250), "n0.5 k0": (.005, 0.0, .1, False, 250),
    "n1 k0": (.01, 0.0, .1, False, 250), "n1 k0.5": (.01, .005, .1, False, 250), "n0.2 k0": (.002, 0.0, .1, False, 250),
    "n0.5 k0 20ms": (.005, 0.0, .02, False, 250), "n0.5 k0 300ms": (.005, 0.0, .3, False, 250), "n0.5 k0 20ms front": (.005, 0.0, .02, True, 250),
}


def files() -> str:
    return f"'{(load().data / 'external/events').as_posix()}/*/events.parquet'"


def games(which: str, part: str = "0/1") -> list[str]:
    i, n = map(int, part.split("/"))
    q = f"select g from {files()} where {FRESH if which == 'fresh' else OLD} group by g having count(*) > 5000 and count(distinct slug) >= 5 order by count(*) desc, g"
    return [r[0] for r in duckdb.sql(q).fetchall()][i::n]


def load_match(g: str, which: str) -> tuple[float, dict[str, list[tuple]]]:
    """Kick-off and, per market, the events in seconds. Recording runs overlap by minutes: the same event counts once."""
    c = duckdb.connect()
    c.execute("set threads=1; set memory_limit='1500MB'")
    gs = c.execute(f"select any_value(gs) from '{(load().data / 'external/events').as_posix()}/*/markets.parquet' where g = ?", [g]).fetchone()[0]
    r = c.execute(f"""select slug, ts, kind, side, price::double p, size::double z, bb::double bb, ba::double ba from (select slug, ts, min(seq) seq, kind, side, price, size, bb, ba from {files()}
        where g = '{g}' and {FRESH if which == 'fresh' else OLD} and ts / 1000.0 between {gs} - 900 and {gs} + {LIVE_S} + 2000 group by all) order by slug, ts, seq""").fetchnumpy()
    s = np.asarray(r["slug"]).astype(str)
    cut = [0, *(np.flatnonzero(s[1:] != s[:-1]) + 1).tolist(), len(s)]
    cols = [(r["ts"] / 1000).tolist()] + [r[k].tolist() for k in ("kind", "side")] + [np.ma.filled(r[k].astype(float), np.nan) for k in ("p", "z", "bb", "ba")]
    bad = lambda v: [None if x != x else x for x in v]
    return gs, {str(s[a]): list(zip(cols[0][a:b], cols[1][a:b], cols[2][a:b], cols[3][a:b].tolist(), cols[4][a:b].tolist(), bad(cols[5][a:b].tolist()), bad(cols[6][a:b].tolist())))
                for a, b in zip(cut, cut[1:]) if b > a}


def mids(ev: list[tuple]) -> tuple[list, list]:
    mt, mm = [], []
    for e in ev:
        if e[1] == 0 and e[5] is not None and e[6] is not None and 0 < e[5] < e[6] < 1:
            m = (e[5] + e[6]) / 2
            if not mm or mm[-1] != m:
                mt.append(e[0])
                mm.append(m)
    return mt, mm


def marked(fills: list[dict], mt: list, mm: list, end: float, **more) -> list[dict]:
    for f in fills:
        f.update(more)
        for h in H:
            j = bisect.bisect_right(mt, f["ts"] + h)
            f[f"m{h}"] = mm[j - 1] if j and f["ts"] + h <= end else None
    return fills


def grid(gs: float, ev: dict[str, list[tuple]], markets: list) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    t = np.arange(gs - 600, gs + LIVE_S + STEP, STEP)
    bid, ask = np.full((len(t), len(markets)), np.nan), np.full((len(t), len(markets)), np.nan)
    for j, m in enumerate(markets):
        q = [(e[0], e[5], e[6]) for e in ev[m.slug] if e[1] == 0]
        if q:
            ts, b, a = (np.array(x, float) for x in zip(*q))
            k = np.searchsorted(ts, t, side="right") - 1
            seen = (k >= 0) & (t - ts[-1] < 1)                                # nothing after the end of the recording
            bid[seen, j], ask[seen, j] = b[k[seen]], a[k[seen]]
    return t, bid, ask


def fair_paths(g: str, which: str, gs: float, ev: dict) -> tuple[list, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Live fair prices of a match, kept on disk because they do not depend on the quoting rule."""
    p = load().data / f"model_live/{which}/{g}.npz"
    markets = [m for s in ev if (m := parse_slug(s, g))]
    if not p.exists():
        t, bid, ask = grid(gs, ev, markets)
        final = duckdb.execute(f"select any_value(score) from '{(load().data / 'clean/markets.parquet').as_posix()}' where slug like ? || '%' and score is not null", [g]).fetchone()[0]
        most = tuple(min(int(x) + 1, 5) for x in final.split("-")[:2]) if final and final.replace("-", "").isdigit() else (4, 4)
        score, fair, ok = live_fair(t, bid, ask, markets, Shape.load(ROOT / "config/goal_rates.json"), most)
        p.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(p, t=t, bid=bid.astype("f4"), ask=ask.astype("f4"), fair=fair.astype("f4"), ok=ok, score=score.astype("i1"), slugs=np.array([m.slug for m in markets]))
    z = np.load(p)
    return z["slugs"].astype(str).tolist(), z["t"], z["fair"].astype(float), z["ok"], z["score"]


def blind(job: tuple[str, str]) -> str:
    g, which = job
    t0, (gs, ev) = time.time(), load_match(*job)
    rows = []
    for s, e in ev.items():
        mt, mm = mids(e)
        if sum(x[1] == 0 for x in e) > 50 and mt:
            for lat in (.3, .1, .02):
                rows += marked(simulate(e, SIZE, lat, gs, gs + LIVE_S), mt, mm, e[-1][0], queue="back", latency=lat, match=g, slug=s)
    save(rows, f"blind_{which}", g)
    return f"{g}: {len(ev)} markets, {len(rows)} fills, {time.time() - t0:.0f} s"


def engine(job: tuple[str, str]) -> str:
    g, which = job
    t0, (gs, ev) = time.time(), load_match(*job)
    slugs, t, fair, ok, score = fair_paths(g, which, gs, ev)
    rows, t1 = [], time.time()
    use = np.where(ok[:, None] & np.isfinite(fair), fair, np.nan)
    for j, s in enumerate(slugs):
        mt, mm = mids(ev[s])
        if not mt or not np.isfinite(use[:, j]).any():
            continue
        v = use[:, j]
        new = np.flatnonzero(np.r_[True, ~((v[1:] == v[:-1]) | (np.isnan(v[1:]) & np.isnan(v[:-1])))])
        # the price computed from quotes up to t is ready 50 ms later
        e = sorted(ev[s] + [(float(t[k]) + .05, 3, None, None if v[k] != v[k] else float(v[k]), None, None, None) for k in new], key=lambda x: x[0])
        for name, (need, keep, lat, front, limit) in VARIANTS.items():
            rows += marked(simulate(e, SIZE, lat, gs, gs + LIVE_S, front=front, limit=limit, need=need, keep=keep), mt, mm, ev[s][-1][0], variant=name, match=g, slug=s)
    save(rows, f"engine_{which}", g)
    return f"{g}: {len(slugs)} markets, usable {ok[t >= gs].mean():.2f}, goals {[tuple(x) for x in score[np.flatnonzero(np.any(np.diff(score, axis=0) != 0, 1)) + 1].tolist()]}, {len(rows)} fills, model {t1 - t0:.0f} s, total {time.time() - t0:.0f} s"


def flow(job: tuple[str, str]) -> str:
    """Blind fills with everything known when a cancel could last have been sent: order flow, model edge, match-wide activity."""
    g, which = job
    t0, (gs, ev) = time.time(), load_match(*job)
    slugs, t, fair, ok, score = fair_paths(g, which, gs, ev)
    lat, moves, hits = .1, {}, {}
    for s, e in ev.items():
        mt, mm = mids(e)
        moves[s] = [x for x, a, b in zip(mt[1:], mm, mm[1:]) if abs(b - a) >= .0049]
        hits[s] = [x[0] for x in e if x[1] == 2]
    all_moves, all_hits = sorted(sum(moves.values(), [])), sorted(sum(hits.values(), []))
    changed = np.flatnonzero(np.any(np.diff(score, axis=0) != 0, 1)) + 1
    rows = []
    for j, s in enumerate(slugs):
        mt, mm = mids(ev[s])
        if not mt:
            continue
        kind = parse_slug(s, g).kind
        for queue in ("back", "front"):
            fs = marked(simulate(ev[s], SIZE, lat, gs, gs + LIVE_S, front=queue == "front"), mt, mm, ev[s][-1][0], queue=queue, match=g, slug=s, kind=kind)
            ask = [(f["ts"] - lat - 1e-3, f["side"]) for f in fs]
            for f, (q, side), x in zip(fs, ask, flow_at(ev[s], ask)):
                k = int((q - .05 - t[0]) // STEP)
                sign = 1 if side == 0 else -1
                live = 0 <= k < len(t) and bool(ok[k]) and fair[k, j] == fair[k, j]
                f.update(zip(FEATURES, x))
                f.update(edge=sign * (fair[k, j] - f["price"]) if live else None, minute=(q - gs) / 60, own_age=q - (f["ts"] - f["age"]),
                         since_goal=float(q - t[changed[changed <= k][-1]]) if 0 <= k and (changed <= k).any() else 9999.0,
                         **{f"fair_move_{w}": sign * float(fair[k, j] - fair[k - w // 2, j]) if live and k >= w // 2 else None for w in (10, 60)},
                         **{f"others_move_{w}": busy(all_moves, moves[s], q, w) for w in (1, 5, 30)}, **{f"others_hit_{w}": busy(all_hits, hits[s], q, w) for w in (1, 5, 30)})
            rows += fs
    save(rows, f"flow_{which}", g)
    return f"{g}: {len(rows)} fills with order flow, {time.time() - t0:.0f} s"


def save(rows: list[dict], name: str, g: str) -> None:
    d = load().data / "replay" / name
    d.mkdir(parents=True, exist_ok=True)
    if rows:
        pq.write_table(pa.Table.from_pylist(rows), d / f"{g}.parquet", compression="zstd")
    else:
        (d / f"{g}.empty").touch()


def main() -> None:
    background()
    what, which, workers, part = (sys.argv[1:] + ["fresh", "3", "0/1"][len(sys.argv) - 2:])[:4]
    if what == "quotes":
        out = load().data / "external/quotes_fresh/all"
        out.mkdir(parents=True, exist_ok=True)
        duckdb.execute(f"""copy (select distinct e.slug, e.g, m.gs, ts, bb::double bid, ba::double ask, seq from {files()} e join (select distinct slug, gs from '{(load().data / 'external/events').as_posix()}/*/markets.parquet') m using (slug)
            where kind = 0 and {FRESH.replace('g like', 'e.g like')} and e.g in ({', '.join(repr(g) for g in games('fresh', part))}) order by e.g, e.slug, ts, seq) to '{(out / 'quotes.parquet').as_posix()}' (compression zstd)""")
        return
    done = load().data / "replay" / f"{what}_{which}"
    jobs = [(g, which) for g in games(which, part) if not (done / f"{g}.parquet").exists() and not (done / f"{g}.empty").exists()]
    # clean processes: a forked copy of a DuckDB connection hangs (Linux default)
    with get_context("spawn").Pool(int(workers), background) as p:
        for line in p.imap_unordered({"blind": blind, "engine": engine, "flow": flow}[what], jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()
