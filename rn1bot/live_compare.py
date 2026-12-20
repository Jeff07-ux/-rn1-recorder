"""Live dry run against the paper replay of the same recorded hour (phase 1 check).

For one UTC hour and each live_dry account, this replays the GitHub recorder's book for that hour with
mmsim.simulate, from the live account's starting point: the same markets, carried inventory, pair-off-only set
and parameters (hours/<YYYYMMDD_HH>.json). It then lists what does not match:

  feed     receive lag of the live engine (health.jsonl) and of the recorder (receive time - server timestamp);
           live reconnects, late events, and book mismatches against the server's best bid and ask
  quotes   share of 10-second samples where live and replay rest the same price on each side
  orders   placements and cancels (live intents against replay intents)
  fills    shadow fills: count, shares, fills matched within 5 s at the same price; mark-outs 10 s and 60 s
           on the recorded book (adverse selection, the maker's slippage)
  rewards  reward and pessimistic reward per market, and minutes with a scoring order
  pick     live markets against the GitHub paper twin's markets for that hour, and the ranking hour each used

It cannot check what needs real orders: the real queue position and fills, the real reward share Polymarket
pays, post-only rejections, order latency, rate limits, and balance and allowance checks.

Run: python -m rn1bot live-compare [--hour YYYYMMDD/HH] [--dir data/state/live_dry] [--wait-min 0]
"""
from __future__ import annotations

import json
import os
import tarfile
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from .bookfills import GH_DIR, REPO, _merge_assets, load
from .live_maker import OUT, PROFILES
from .mmsim import Params, _markouts, simulate

RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
LATENCIES = (50, 100, 300, 1000)     # order latency (ms) of the delay-sensitivity replays
SAMPLE_MS = 10_000
MATCH_MS = 5_000


def rtt_check(n: int = 10) -> dict:
    """Network round trip (ms) from this machine to the exchange API: n GETs of the public /time endpoint over
    one kept-alive HTTPS connection (the first, with the TLS handshake, is reported apart). No key, no order."""
    from .http import CLOB_API
    s = requests.Session()
    out = []
    for _ in range(n + 1):
        t = time.perf_counter()
        try:
            s.get(CLOB_API + "/time", timeout=10).raise_for_status()
        except Exception:  # noqa: BLE001
            continue
        out.append((time.perf_counter() - t) * 1000)
        time.sleep(0.2)
    if len(out) < 2:
        return {}
    w = np.array(out[1:])
    return {"rtt_cold_ms": out[0], "rtt_p50_ms": float(np.median(w)), "rtt_p95_ms": float(np.quantile(w, 0.95)),
            "rtt_min_ms": float(w.min())}


def _hdr() -> dict:
    return {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.getenv("GITHUB_TOKEN") else {}


def fetch_hour(key: str, dest: Path, wait_min: float = 0.0, prefix: str = "rwd") -> list[Path]:
    """Recorder roots holding hour `key` (YYYYMMDD/HH), largest recording first. Downloads only that hour's
    tar files from release <prefix>-YYYYMMDD, waiting up to wait_min minutes for them to appear."""
    day, hh = key.split("/")
    patt = f"{prefix}_{day}_{hh}_"
    deadline = time.time() + wait_min * 60
    assets: list = []
    while True:
        r = requests.get(f"https://api.github.com/repos/{REPO}/releases/tags/{prefix}-{day}", headers=_hdr(), timeout=30)
        if r.ok:
            assets = [a for a in r.json().get("assets", []) if a["name"].startswith(patt) and a["name"].endswith(".tar")]
        if assets or time.time() >= deadline:
            break
        print(f"waiting for {patt}*.tar ...", flush=True)
        time.sleep(60)
    dest.mkdir(parents=True, exist_ok=True)
    seen_f = dest / "downloaded.txt"
    seen = set(seen_f.read_text().split()) if seen_f.exists() else set()
    roots = []
    for a in sorted(assets, key=lambda a: -a["size"]):
        run = a["name"][:-4].split("_")[-1]
        root = dest / run / "recorder"
        if not any(root.glob(f"{day}/{hh}_book_*.parquet")):
            tmp = dest / a["name"]
            with requests.get(a["browser_download_url"], stream=True, timeout=300) as resp:
                resp.raise_for_status()
                with open(tmp, "wb") as f:
                    for chunk in resp.iter_content(1 << 20):
                        f.write(chunk)
            before = {f: f.read_text().splitlines() for f in (dest / run).glob("**/assets*.jsonl")}
            with tarfile.open(tmp) as t:
                t.extractall(dest / run, filter="data")
            for f, old in before.items():
                _merge_assets(f, old)
            tmp.unlink()
            seen.add(a["name"])
            seen_f.write_text("\n".join(sorted(seen)))
            print(f"fetched {a['name']} ({a['size'] / 1e6:.1f} MB)", flush=True)
        roots.append(root)
    return roots


# ---------------------------------------------------------------- intents to quote timelines and fills
def _norm_live(ints: list[dict]) -> list[tuple]:
    """(t, first token, side, action, oid, price on the first token's scale, size)"""
    out = []
    for i in ints:
        if i.get("action") not in ("place", "cancel", "fill") or not i.get("first"):
            continue
        p = i.get("p_first")
        if p is None:
            o = i.get("order") or {}
            p = o.get("price") if i.get("q") == "bid" else 1 - float(o.get("price") or 0)
        out.append((int(i["t"]), i["first"], i["q"], i["action"], i.get("oid"), float(p),
                    float((i.get("order") or {}).get("size") or 0)))
    return sorted(out, key=lambda x: x[0])


def _norm_replay(ints: list[dict]) -> list[tuple]:
    return sorted(((int(i["t"]), i["token"], i["side"], i["action"], i.get("oid"), float(i["price"]), float(i["size"]))
                   for i in ints if i["action"] in ("place", "cancel", "fill")), key=lambda x: x[0])


def timelines(ev: list[tuple], start: dict | None = None) -> dict:
    """(first token, side) -> [(t, resting price or None)] from normalized intents. start: resting orders at the
    hour's start, {(first, side): (price, size, oid)}."""
    cur = dict(start or {})
    out: dict = defaultdict(list)
    for k, (p, z, oid) in cur.items():
        out[k].append((0, p))
    for t, tid, side, act, oid, p, z in ev:
        k = (tid, side)
        c = cur.get(k)
        if act == "place":
            cur[k] = (p, z, oid)
            out[k].append((t, p))
        elif act == "cancel":
            if c is not None and (c[2] == oid or c[2] is None):
                cur.pop(k)
                out[k].append((t, None))
        elif act == "fill" and c is not None and c[2] == oid:
            left = c[1] - z
            if left <= 1e-9:
                cur.pop(k)
                out[k].append((t, None))
            else:
                cur[k] = (c[0], left, oid)
    return out


def _at(tl: list, t: int):
    p = None
    for tt, pp in tl:
        if tt > t:
            break
        p = pp
    return p


def quote_agreement(live_tl: dict, rep_tl: dict, t0: int, t1: int) -> pd.DataFrame:
    rows = []
    for k in set(live_tl) | set(rep_tl):
        lt, rp = live_tl.get(k, []), rep_tl.get(k, [])
        c = defaultdict(int)
        for t in range(t0, t1, SAMPLE_MS):
            a, b = _at(lt, t), _at(rp, t)
            if a is None and b is None:
                c["both_off"] += 1
            elif a is None:
                c["replay_only"] += 1
            elif b is None:
                c["live_only"] += 1
            elif abs(a - b) < 1e-9:
                c["same"] += 1
            else:
                c["diff_price"] += 1
        n = sum(c.values()) or 1
        rows.append({"token": k[0], "side": k[1], **{x: c[x] / n * 100 for x in
                                                     ("same", "both_off", "diff_price", "live_only", "replay_only")}})
    return pd.DataFrame(rows)


def fills_frame(ev: list[tuple]) -> pd.DataFrame:
    f = [(tid, t, "yes" if side == "bid" else "no", p if side == "bid" else 1 - p, z, np.nan, side, p)
         for t, tid, side, act, oid, p, z in ev if act == "fill"]
    return pd.DataFrame(f, columns=["token", "t", "side", "cost", "size", "mid_at_fill", "q", "p_first"])


def match_fills(a: pd.DataFrame, b: pd.DataFrame) -> int:
    used = set()
    n = 0
    for r in a.itertuples():
        for j, s in enumerate(b.itertuples()):
            if j in used or s.token != r.token or s.q != r.q or abs(s.p_first - r.p_first) > 1e-9:
                continue
            if abs(s.t - r.t) <= MATCH_MS:
                used.add(j)
                n += 1
                break
    return n


def _mo(fl: pd.DataFrame, book: pd.DataFrame) -> tuple[float, float]:
    if fl.empty:
        return float("nan"), float("nan")
    m = _markouts(fl[["token", "t", "side", "cost", "size", "mid_at_fill"]].copy(), book, set(fl.token))
    w = m["size"]
    return tuple(float((m[c] * w).sum() / w[m[c].notna()].sum()) if m[c].notna().any() else float("nan")
                 for c in ("mo_10_c", "mo_60_c"))


def _twin_rows(twin: str, bankroll: float, key: str) -> pd.DataFrame | None:
    url = f"{RAW}{twin}/bankroll_{bankroll / 1000:g}k/markets.csv"
    try:
        r = requests.get(url, timeout=60)
        if not r.ok:
            return None
        from io import StringIO
        m = pd.read_csv(StringIO(r.text), dtype={"token": str, "hour": str})
        return m[m.hour == key]
    except Exception:  # noqa: BLE001 - the twin is optional context
        return None


def _health(d: Path, t0: int, t1: int) -> dict:
    out = defaultdict(float)
    lags = []
    f = d / "health.jsonl"
    if not f.exists():
        return {}
    for line in f.read_text(encoding="utf-8").splitlines():
        try:
            h = json.loads(line)
        except ValueError:
            continue
        if h.get("event") != "minute" or not (t0 / 1000 < h["rt"] <= t1 / 1000 + 60):
            continue
        for k in ("reconnects", "late", "book_checks", "book_mismatch", "events", "msgs"):
            out[k] += h.get(k) or 0
        if h.get("lag_ms") is not None:
            lags.append(h["lag_ms"])
        if h.get("rtt_ms") is not None:
            out.setdefault("_rtt", []).append(h["rtt_ms"])
    r = out.pop("_rtt", [])
    out["rtt_ms_median"] = float(np.median(r)) if r else float("nan")
    out["lag_ms_mean"] = float(np.mean(lags)) if lags else float("nan")
    out["lag_ms_max_minute"] = float(np.max(lags)) if lags else float("nan")
    return dict(out)


# ---------------------------------------------------------------- one account, one hour
def compare_account(d: Path, name: str, key: str, roots: list[Path], live_dir: Path) -> dict:
    hk = key.replace("/", "_")
    snap_f, end_f = d / "hours" / f"{hk}.json", d / "hours" / f"{hk}_end.json"
    if not snap_f.exists() or not end_f.exists():
        return {"account": name, "error": f"no live snapshot for {key} (hours/{hk}.json and _end.json)"}
    snap, end = json.loads(snap_f.read_text()), json.loads(end_f.read_text())
    t0, t1 = int(snap["t0"]), int(end["t1"])
    prm = Params(**snap["params"])
    toks = {t for pair in snap["pairs"].values() for t in (pair or [])}
    root = roots[0]
    rec = load(root, only=key, keep_tokens=toks)
    # replay only the minutes live covered (a partial first or last hour): the replay then starts at the live
    # start with an empty book, which fills from the next snapshots
    partial = t0 > rec["book"].ts_ms.min() + 60_000 or t1 < rec["book"].ts_ms.max() - 60_000
    if partial:
        rec = dict(rec, book=rec["book"][(rec["book"].ts_ms >= t0) & (rec["book"].ts_ms <= t1)].reset_index(drop=True))
    rep_ints: list = []
    res, fl = simulate(rec, prm, init={t: tuple(v) for t, v in snap["init"].items()}, tokens=set(snap["markets"]),
                       reduce_only=set(snap["reduce_only"]), on_intent=rep_ints.append)
    book = rec["book"]
    recorded = set(res.token) if not res.empty else set()
    # delay sensitivity: the same replay at other order latencies, and at the measured one (feed lag + network)
    hl = _health(live_dir, t0, t1)
    net = rtt_check()
    meas = None
    lag, rtt = hl.get("lag_ms_mean", float("nan")), hl.get("rtt_ms_median", float("nan"))
    rtt = rtt if rtt == rtt else net.get("rtt_p50_ms", float("nan"))
    if lag == lag and rtt == rtt:
        meas = int(round((max(lag, 0) + rtt) / 10) * 10)
    sens = []
    from dataclasses import replace as _replace
    for lat in sorted(set(LATENCIES) | ({meas} if meas else set())):
        if lat == prm.latency_ms:
            r_, f_ = res, fl
        else:
            r_, f_ = simulate(rec, _replace(prm, latency_ms=lat), init={t: tuple(v) for t, v in snap["init"].items()},
                              tokens=set(snap["markets"]), reduce_only=set(snap["reduce_only"]))
        w = f_["size"] if len(f_) else None
        sens.append({"latency_ms": lat, "measured": lat == meas,
                     "reward": float(r_.reward.sum()) if len(r_) else 0.0,
                     "reward_pes": float(r_.reward_pes.sum()) if len(r_) else 0.0,
                     "fill_pnl": float(r_.pnl_mark.sum()) if len(r_) else 0.0, "fills": len(f_),
                     "shares": float(w.sum()) if w is not None else 0.0,
                     "mo60_c": float((f_.mo_60_c * w).sum() / w[f_.mo_60_c.notna()].sum())
                     if w is not None and f_.mo_60_c.notna().any() else float("nan")})
    live_res = pd.DataFrame(end["results"])
    # this account's live intents of the hour
    f = d / "intents" / f"{key}.jsonl"
    live_ints = [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines()] if f.exists() else []
    lev, rev = _norm_live(live_ints), _norm_replay(rep_ints)
    start = {}
    for tid, sides in (snap.get("open_orders") or {}).items():
        for side, o in zip(("bid", "ask"), sides):
            if o:
                start[(tid, side)] = (float(o[0]), float(o[1]), o[2] if len(o) > 2 else None)
    rb = book[book.kind != 2]
    r0 = int(rb.ts_ms.min()) if len(rb) else t0
    qa = quote_agreement(timelines(lev, start), timelines(rev), max(t0, r0), t1)
    lf, rf = fills_frame(lev), fills_frame(rev)
    matched = match_fills(lf, rf) if len(lf) and len(rf) else 0
    lmo, rmo = _mo(lf, book), _mo(rf, book)
    # per market
    cols = ["reward", "reward_pes", "minutes", "minutes_scored", "notional", "pnl_mark"]
    L = live_res.set_index("token")[cols] if not live_res.empty else pd.DataFrame(columns=cols)
    R = res.set_index("token")[cols] if not res.empty else pd.DataFrame(columns=cols)
    per = L.join(R, lsuffix="_live", rsuffix="_rep", how="outer")
    q = {t: (live_res.set_index("token").question.get(t) if not live_res.empty else None) for t in per.index}
    per["question"] = pd.Series(q)
    if len(qa):
        per = per.join(qa.groupby("token")[["same", "both_off", "diff_price", "live_only", "replay_only"]].mean(), how="left")
    rec_lag = (book.rt - book.ts_ms / 1000.0) * 1000
    twin = PROFILES.get(name, {}).get("paper_twin")
    tw = _twin_rows(twin, float(snap["bankroll"]), key) if twin else None
    out = {
        "account": name, "hour": key, "t0": t0, "t1": t1, "live_minutes": (t1 - t0) / 60000, "partial": partial,
        "recorded_runs": [str(r.parent.name) for r in roots], "rank_tag": snap.get("rank_tag"),
        "markets_live": len(snap["markets"]), "markets_not_recorded": sorted(set(snap["markets"]) - recorded),
        "reward_live": float(live_res.reward.sum()) if not live_res.empty else 0.0,
        "reward_rep": float(res.reward.sum()) if not res.empty else 0.0,
        "reward_pes_live": float(live_res.reward_pes.sum()) if not live_res.empty else 0.0,
        "reward_pes_rep": float(res.reward_pes.sum()) if not res.empty else 0.0,
        "fill_pnl_live": float(live_res.pnl_mark.sum()) if not live_res.empty else 0.0,
        "fill_pnl_rep": float(res.pnl_mark.sum()) if not res.empty else 0.0,
        "fills_live": len(lf), "fills_rep": len(rf), "fills_matched": matched,
        "shares_live": float(lf["size"].sum()) if len(lf) else 0.0, "shares_rep": float(rf["size"].sum()) if len(rf) else 0.0,
        "mo10_live_c": lmo[0], "mo60_live_c": lmo[1], "mo10_rep_c": rmo[0], "mo60_rep_c": rmo[1],
        "places_live": sum(1 for x in lev if x[3] == "place"), "places_rep": sum(1 for x in rev if x[3] == "place"),
        "cancels_live": sum(1 for x in lev if x[3] == "cancel"), "cancels_rep": sum(1 for x in rev if x[3] == "cancel"),
        "invalid_live": sum(1 for i in live_ints if i.get("action") == "place" and i.get("ok") is False),
        "invalid_issues": sorted({x for i in live_ints for x in i.get("issues", [])}),
        "quote_same_pct": float(qa.same.mean()) if len(qa) else float("nan"),
        "quote_agree_pct": float((qa.same + qa.both_off).mean()) if len(qa) else float("nan"),
        "quote_diff_price_pct": float(qa.diff_price.mean()) if len(qa) else float("nan"),
        "quote_live_only_pct": float(qa.live_only.mean()) if len(qa) else float("nan"),
        "quote_replay_only_pct": float(qa.replay_only.mean()) if len(qa) else float("nan"),
        "recorder_lag_ms_p50": float(rec_lag.median()) if len(rec_lag) else float("nan"),
        "recorder_lag_ms_p95": float(rec_lag.quantile(0.95)) if len(rec_lag) else float("nan"),
        **{f"live_{k}": v for k, v in hl.items()}, **{f"net_{k}": v for k, v in net.items()},
        "measured_latency_ms": meas, "sensitivity": sens,
        "twin": twin, "twin_markets": None if tw is None else int((tw.rate_per_day > 0).sum()),
        "twin_overlap": None if tw is None else len(set(tw.token) & set(snap["markets"])),
        "twin_reward": None if tw is None else float(tw.reward.sum()),
        "twin_fill_pnl": None if tw is None else float(tw.pnl_mark.sum()),
        "per_market": per.reset_index().rename(columns={"index": "token"}).to_dict("records"),
    }
    return out


def mismatches(o: dict) -> list[str]:
    """Plain-language list of what does not match, with the size of each gap."""
    L = []
    if o.get("markets_not_recorded"):
        L.append(f"{len(o['markets_not_recorded'])} live markets are not in the recording, so they have no replay.")
    rl, rr = o["reward_live"], o["reward_rep"]
    if max(rl, rr) > 0 and abs(rl - rr) > 0.1 * max(rl, rr):
        L.append(f"Reward differs: live ${rl:.2f} against replay ${rr:.2f} ({(rl - rr) / max(rr, 1e-9) * 100:+.0f}%).")
    if o["quote_agree_pct"] == o["quote_agree_pct"] and o["quote_agree_pct"] < 90:
        L.append(f"Quotes agree in {o['quote_agree_pct']:.0f}% of 10-s samples (same price {o['quote_same_pct']:.0f}%, "
                 f"different price {o['quote_diff_price_pct']:.0f}%, live only {o['quote_live_only_pct']:.0f}%, "
                 f"replay only {o['quote_replay_only_pct']:.0f}%).")
    if o["fills_live"] or o["fills_rep"]:
        if o["fills_matched"] < max(o["fills_live"], o["fills_rep"]):
            L.append(f"Fills: live {o['fills_live']} ({o['shares_live']:.0f} shares), replay {o['fills_rep']} "
                     f"({o['shares_rep']:.0f} shares), {o['fills_matched']} matched within 5 s at the same price.")
    if abs(o["fill_pnl_live"] - o["fill_pnl_rep"]) > 1.0:
        L.append(f"Fill PnL differs: live ${o['fill_pnl_live']:.2f} against replay ${o['fill_pnl_rep']:.2f}.")
    pl, pr = o["places_live"], o["places_rep"]
    if max(pl, pr) and abs(pl - pr) > 0.2 * max(pl, pr):
        L.append(f"Order placements: live {pl} against replay {pr} (cancels {o['cancels_live']} / {o['cancels_rep']}).")
    lag = o.get("live_lag_ms_mean", float("nan"))
    if lag == lag and o["recorder_lag_ms_p50"] == o["recorder_lag_ms_p50"] and abs(lag - o["recorder_lag_ms_p50"]) > 1000:
        L.append(f"Feed lag differs: live {lag:.0f} ms mean, recorder {o['recorder_lag_ms_p50']:.0f} ms median.")
    bc, bm = o.get("live_book_checks", 0), o.get("live_book_mismatch", 0)
    if bc and bm / bc > 0.01:
        L.append(f"Live book differs from the server's best in {bm / bc * 100:.1f}% of {int(bc)} checks.")
    if o.get("live_reconnects"):
        L.append(f"Live feed reconnected {int(o['live_reconnects'])} times.")
    if o.get("live_late"):
        L.append(f"{int(o['live_late'])} live events arrived after later ones were processed.")
    if o["invalid_live"]:
        L.append(f"{o['invalid_live']} live placements would be rejected: {', '.join(o['invalid_issues'])}.")
    if o.get("twin_overlap") is not None and o["twin_markets"] is not None and o["twin_overlap"] < o["markets_live"]:
        L.append(f"Paper twin {o['twin']} quoted {o['twin_markets']} markets this hour, {o['twin_overlap']} of them shared "
                 f"with live (its inventory and ranking hour differ).")
    return L or ["Nothing above the thresholds."]


STRUCTURAL = [
    "The live book runs on without a break across hours; the replay starts each hour from that hour's recorded "
    "files, so its book is incomplete until each token's first snapshot.",
    "Live orders stay in place across the hour boundary; the replay starts the hour with no orders, so its queue "
    "positions start at the back.",
    "Live and the recorder are two websocket clients: messages can arrive in a different order or with different "
    "delays, and either can miss messages during a reconnect.",
    "Live picks with the newest ranking on GitHub (usually one hour older than the one paper uses for the hour).",
    "Live meta (pool rate, minimum size) refreshes every 10 minutes; the replay uses the recorder's last refresh "
    "of the hour.",
]


def report(rows: list[dict], key: str, live_dir: Path) -> Path:
    L = [f"# Live dry run against the paper replay, hour {key} UTC", "",
         "Each account's recorded hour is replayed from the live account's own starting point (same markets, "
         "inventory, pair-off-only set and parameters). Both sides are estimates: no order was sent.", ""]
    for o in rows:
        L.append(f"## {o['account']}")
        if "error" in o:
            L += ["", o["error"], ""]
            continue
        L += ["", *(["Partial hour: the replay covers only the live minutes and starts with an empty book, so its "
                     "first minutes quote less than live."] if o.get("partial") else []),
              f"Live covered {o['live_minutes']:.0f} minutes, {o['markets_live']} markets, ranking from paper hour "
                  f"{o['rank_tag']}. Recording run(s): {', '.join(o['recorded_runs'])}.", "",
              "| | Live | Replay |", "|---|---|---|",
              f"| Reward $ | {o['reward_live']:.2f} | {o['reward_rep']:.2f} |",
              f"| Reward, pessimistic $ | {o['reward_pes_live']:.2f} | {o['reward_pes_rep']:.2f} |",
              f"| Fill PnL $ (shadow) | {o['fill_pnl_live']:.2f} | {o['fill_pnl_rep']:.2f} |",
              f"| Fills (shares) | {o['fills_live']} ({o['shares_live']:.0f}) | {o['fills_rep']} ({o['shares_rep']:.0f}) |",
              f"| Mark-out 10 s / 60 s (c) | {o['mo10_live_c']:+.2f} / {o['mo60_live_c']:+.2f} | {o['mo10_rep_c']:+.2f} / {o['mo60_rep_c']:+.2f} |",
              f"| Placements / cancels | {o['places_live']} / {o['cancels_live']} | {o['places_rep']} / {o['cancels_rep']} |",
              f"| Feed lag (ms) | {o.get('live_lag_ms_mean', float('nan')):.0f} mean, worst minute {o.get('live_lag_ms_max_minute', float('nan')):.0f} | "
              f"{o['recorder_lag_ms_p50']:.0f} median, p95 {o['recorder_lag_ms_p95']:.0f} |",
              f"| Book checks against the server (mismatches) | {int(o.get('live_book_checks', 0))} ({int(o.get('live_book_mismatch', 0))}) | |",
              f"| Network round trip to the exchange API (ms) | {o.get('live_rtt_ms_median', float('nan')):.0f} median during the run; at compare time "
              f"{o.get('net_rtt_p50_ms', float('nan')):.0f} median, p95 {o.get('net_rtt_p95_ms', float('nan')):.0f}, first (TLS) {o.get('net_rtt_cold_ms', float('nan')):.0f} | |",
              "", f"Quotes: same price {o['quote_same_pct']:.0f}% of samples, both off {o['quote_agree_pct'] - o['quote_same_pct']:.0f}%, "
                  f"different price {o['quote_diff_price_pct']:.0f}%, live only {o['quote_live_only_pct']:.0f}%, "
                  f"replay only {o['quote_replay_only_pct']:.0f}%.", "",
              "**Order latency sensitivity** (replay of the same hour; the engine uses 300 ms; *measured* = live feed "
              "lag + network round trip, a floor: it leaves out the exchange's own processing):", "",
              "| Order latency | Reward $ | Reward pes $ | Fill PnL $ | Fills (shares) | Mark-out 60 s (c) |", "|---|---|---|---|---|---|"]
        for x in o.get("sensitivity", []):
            L.append(f"| {x['latency_ms']} ms{' (measured)' if x['measured'] else ''} | {x['reward']:.2f} | {x['reward_pes']:.2f} | "
                     f"{x['fill_pnl']:.2f} | {x['fills']} ({x['shares']:.0f}) | {x['mo60_c']:+.2f} |")
        L += ["", "**What does not match:**", ""]
        L += [f"- {x}" for x in mismatches(o)]
        L += ["", "| Market | Reward live | Reward replay | Fill PnL live | Fill PnL replay | Same quote % | Live only % | Replay only % |",
              "|---|---|---|---|---|---|---|---|"]
        for m in sorted(o["per_market"], key=lambda m: -(m.get("reward_live") or 0)):
            g = lambda k: m.get(k) if m.get(k) == m.get(k) and m.get(k) is not None else float("nan")
            L.append(f"| {str(m.get('question') or m['token'][-8:])[:60]} | {g('reward_live'):.3f} | {g('reward_rep'):.3f} | "
                     f"{g('pnl_mark_live'):.2f} | {g('pnl_mark_rep'):.2f} | {g('same'):.0f} | {g('live_only'):.0f} | {g('replay_only'):.0f} |")
        L.append("")
    L += ["## Known structural differences", ""] + [f"- {x}" for x in STRUCTURAL]
    L += ["", "## Not checkable without real orders", "",
          "- Real queue position and real fills (the shadow fills on both sides come from the same queue model).",
          "- The real reward share: Polymarket scores our real orders against everyone else's.",
          "- Post-only rejections, order placement and cancel latency, rate limits, balance and allowance checks."]
    out = live_dir / f"COMPARE_{key.replace('/', '_')}.md"
    out.write_text("\n".join(L), encoding="utf-8")
    (live_dir / f"COMPARE_{key.replace('/', '_')}.json").write_text(json.dumps(rows, default=str, indent=1))
    return out


def last_full_hour(live_dir: Path) -> str | None:
    best = None
    for led in live_dir.glob("*/ledger.csv"):
        d = pd.read_csv(led, dtype={"hour": str})
        d = d[d.hours_covered >= 0.98]
        if len(d):
            best = max(best or "", d.hour.iloc[-1])
    return best


def main(hour: str | None = None, live_dir: Path | None = None, dest: Path | None = None, wait_min: float = 0.0) -> Path:
    live_dir = live_dir or OUT
    key = hour or last_full_hour(live_dir)
    if not key:
        raise SystemExit(f"no complete live hour in {live_dir}")
    roots = fetch_hour(key, dest or GH_DIR / "rewards", wait_min)
    if not roots:
        raise SystemExit(f"hour {key} is not on the rwd release yet; retry later or pass --wait-min")
    rows = []
    for d in sorted(p for p in live_dir.iterdir() if p.is_dir() and (p / "hours").exists()):
        print(f"comparing {d.name} {key} ...", flush=True)
        rows.append(compare_account(d, d.name, key, roots, live_dir))
    out = report(rows, key, live_dir)
    print(f"report {out}")
    return out
