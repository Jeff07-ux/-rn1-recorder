"""Fit the score model to every recorded match on a 2-second grid.   python -m model.panel [workers] [poisson | fresh]

Writes data/model_shape/<match>.npz (data/model with `poisson`; `fresh` reads quotes_fresh, writes model_fresh): times, bid, ask, mu, score, fair, loo (market minus the model fitted to the other markets), markets.
The current score is not recorded, so it is the path of scores that explains the prices best. That path uses later prices, hence
tests skip the time around goals; a live system reads the score from a feed.
"""
from __future__ import annotations

import sys
import time
from multiprocessing import get_context

import duckdb
import numpy as np

from common.config import ROOT, background, load

from .shape import Shape
from .soccer import fit, goal_grid, leave_one_out, parse_slug, price

STEP = 2.0
QUOTES, SHAPED = ("external/quotes_fresh", "model_fresh") if "fresh" in sys.argv else ("external/quotes", "model_shape")


def weights(bid, ask):
    s = ask - bid
    ok = (bid > 0) & (ask < 1) & (s > 0) & (s <= .10)
    return np.where(ok, 1 / ((np.where(ok, s, 1) / 2) ** 2 + .005 ** 2) / 1e4, 0.0)


def score_path(cost: np.ndarray, scores: list[tuple[int, int]], switch: float) -> np.ndarray:
    """Cheapest path through scores; one goal at a time costs `switch`, taking a goal back (VAR) costs three times that."""
    n = len(scores)
    move = np.full((n, n), np.inf)
    for i, (h, a) in enumerate(scores):
        for j, (h2, a2) in enumerate(scores):
            d = (h2 - h, a2 - a)
            move[i, j] = 0 if d == (0, 0) else switch if d in ((1, 0), (0, 1)) else 3 * switch if d in ((-1, 0), (0, -1)) else np.inf
    best, back = np.where(np.arange(n) == scores.index((0, 0)), 0, np.inf) + cost[0], []
    for c in cost[1:]:
        t = best[:, None] + move
        k = t.argmin(0)
        back.append(k)
        best = t[k, np.arange(n)] + c
    path = [int(best.argmin())]
    for k in reversed(back):
        path.append(int(k[path[-1]]))
    return np.array(path[::-1])


def build(job: tuple[str, bool]) -> str:
    g, plain = job
    t0 = time.time()
    shape = Shape({k: 1.0 for k in range(-3, 4)}) if plain else Shape.load(ROOT / "config/goal_rates.json")
    cfg = load()
    c = duckdb.connect()
    c.execute("set threads=1; set memory_limit='600MB'")
    rows = c.execute(f"select slug, ts, bid, ask, gs from '{(cfg.data / QUOTES).as_posix()}/*/quotes.parquet' where g = ? order by slug, ts", [g]).fetchnumpy()
    gs = float(rows["gs"][0])
    settle = {s: (p, sc) for s, p, sc in c.execute(f"select slug, p0, score from '{(cfg.data / 'clean/markets.parquet').as_posix()}' where slug like ? || '%'", [g]).fetchall()}
    markets, cols = [], []
    slugs, first = np.unique(rows["slug"].astype(str), return_index=True)
    ends = list(first[1:]) + [len(rows["slug"])]
    lo, hi = max(rows["ts"].min() / 1000, gs - 600), min(rows["ts"].max() / 1000, gs + 7800)
    t = np.arange(np.ceil(lo), hi, STEP)
    for s, i, j in zip(slugs, first, ends):
        m = parse_slug(s, g)
        if m is None:
            continue
        k = np.searchsorted(rows["ts"][i:j] / 1000, t, side="right") - 1
        b, a = (np.where(k >= 0, rows[x][i:j][np.maximum(k, 0)], np.nan) for x in ("bid", "ask"))
        markets.append(m)
        cols.append((b, a))
    if len(markets) < 5 or len(t) < 300:
        return f"{g}: too little data ({len(markets)} markets)"
    bid, ask = (np.stack([x[q] for x in cols], 1).astype(float) for q in (0, 1))
    w = np.nan_to_num(weights(bid, ask))
    mid = (bid + ask) / 2
    known = [(m, settle[m.slug][0]) for m in markets if m.slug in settle and settle[m.slug][0] in (0.0, 1.0)]
    finals = [(h, a) for h in range(9) for a in range(9) if all(m.pays(h, a) == p for m, p in known)] if known else []
    score_text = next((v[1] for v in settle.values() if v[1]), None)
    final = tuple(map(int, score_text.split("-")[:2])) if score_text and score_text.replace("-", "").isdigit() else finals[0] if finals else (4, 4)
    agree = final in finals if finals else None
    scores = [(h, a) for h in range(final[0] + 1) for a in range(final[1] + 1)]
    every = 5                                                                 # score path on a 10-second grid
    cost = np.stack([np.where((w[::every] > 0).sum(1) >= 4, fit(mid[::every], w[::every], goal_grid(markets, *s), steps=12)[1], 0) for s in scores], 1)
    path = np.repeat(score_path(np.minimum(cost, .01), scores, .02), every)[:len(t)]
    mu, fair, loo, err = np.full((len(t), 2), np.nan), np.full(mid.shape, np.nan), np.full(mid.shape, np.nan), np.full(len(t), np.nan)
    enough = (w > 0).sum(1) >= 4
    for k, s in enumerate(scores):
        idx = np.flatnonzero((path == k) & enough)
        for part in np.array_split(idx, max(1, len(idx) // 1500)):
            if len(part):
                grid = goal_grid(markets, *s)
                mu[part], err[part], fair[part] = shape.fit(mid[part], w[part], markets, *s)
                c = fair[part] - price(mu[part], grid)[0]
                loo[part] = leave_one_out(mid[part] - c, w[part], mu[part], grid)
    out = cfg.data / ("model" if plain else SHAPED)
    out.mkdir(exist_ok=True)
    np.savez_compressed(out / f"{g}.npz", t=t, gs=gs, bid=bid.astype("f4"), ask=ask.astype("f4"), mu=mu.astype("f4"), fair=fair.astype("f4"), loo=loo.astype("f4"),
                        err=err.astype("f4"), score=np.array(scores)[path].astype("i1"), slugs=np.array([m.slug for m in markets]), final=np.array(final))
    ch = np.flatnonzero(np.diff(path))
    goals = " ".join(f"{(t[i + 1] - gs) / 60:.0f}'{scores[path[i + 1]][0]}-{scores[path[i + 1]][1]}" for i in ch)
    e = np.sqrt(np.nanmedian(err)) * 100
    return f"{g}: {len(markets)} markets, final {final} agrees {agree}, median error {e:.2f}c, goals {goals}, {time.time() - t0:.0f} s"


def main() -> None:
    background()
    cfg = load()
    games = [r[0] for r in duckdb.sql(f"select g from '{(cfg.data / QUOTES).as_posix()}/*/quotes.parquet' group by 1 having count(*) > 5000 order by count(*) desc").fetchall()]
    plain = "poisson" in sys.argv
    games = [(g, plain) for g in games if not (cfg.data / ("model" if plain else SHAPED) / f"{g}.npz").exists()]
    # clean processes: a forked copy of a DuckDB connection hangs (Linux default)
    with get_context("spawn").Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 3, background) as p:
        for line in p.imap_unordered(build, games):
            print(line, flush=True)


if __name__ == "__main__":
    main()
