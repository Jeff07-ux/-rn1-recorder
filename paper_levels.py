"""Three $500 paper accounts that post on both sides of the Bitcoin and Ethereum price-level markets (2026-12-22). No real orders, no secrets.

Markets: "Will Bitcoin / Ethereum dip to / reach $X", price levels that exist both "in December" and "by December 31, 2026" (as in the rough backtest).
Fair price: the book's own mid price turned into an implied volatility (one-touch formula, P = 2 N(-a |ln(level / price)|), mean of `a` over the last
5 minutes), then priced again with the live Binance price. So a Binance move shifts the quotes at once, a jump of the book alone only slowly.
Quotes: 50 shares on each side, `edge` below / above fair, 0.5c shift per 50 shares held, at most 100 shares net a market, fair price 5c to 95c.
Reaction time: prices are seen 3 s late and every order or cancel takes 2 s more, so an old quote stays exposed for about 5 s. No fees (posted orders), no rebates counted. Fills: only recorded trades, behind the displayed queue
(simulate() of paper_btc.py). Each order may use the whole cash balance, as on Polymarket; a fill never uses more cash than there is.
Accounts, fixed on 2026-12-22 before any result of this test: level_2c, level_3c (each market alone), level_2c_twin (both markets of a level count as one position).
Usage: python paper_levels.py [--local RECORDER_DIR] [--out DIR] [--start YYYYMMDDHH] [--max N]"""
import argparse, csv, gzip, json, math, os, shutil, tarfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import requests

from paper_btc import cdf, simulate
from rn1bot.bookfills import REPO
from rn1bot.http import GAMMA_API, Http

ROOT = Path(__file__).resolve().parent
NAME, BANK, START, STEP, LAG, SMOOTH, MAX_SPREAD, SNAP_GAP = "paper_levels", 500.0, "2026122205", 1.0, 3.0, 300, .06, 600
BASE = dict(delay=2.0, step=STEP, size=50.0, max_net=100.0, skew=.002, kinds=("month", "year"), overcommit=True)      # skew: per 20 shares
ACCOUNTS = {"level_2c": dict(BASE, edge=.02), "level_3c": dict(BASE, edge=.03), "level_2c_twin": dict(BASE, edge=.02, twin=True)}
COINS = ("bitcoin", "ethereum")                           # the recording also has Solana since 2026-12-22; the accounts of this file and paper_maker.py do not trade it
EVENTS = [f"what-price-will-{c}-hit-{p}" for c in COINS for p in ("before-2027", "in-december-2026")]
_Z = np.linspace(-4.5, 0, 9001)
_P = 2 * np.array([NormalDist().cdf(z) for z in _Z])


def start_of(key: str) -> datetime:
    return datetime.strptime(key, "%Y%m%d%H").replace(tzinfo=timezone.utc)


def jl(root: Path, day: str, hh: str, name: str) -> list:
    out = []
    for f in root.glob(f"{day}/{hh}_{name}.jsonl.gz"):
        try:
            with gzip.open(f, "rt", encoding="utf-8") as g:
                out += [json.loads(line) for line in g]
        except (EOFError, ValueError):
            pass                                          # a file still being written ends inside a gzip member
    return out


def read_hour(root: Path, day: str, hh: str) -> tuple[list, dict, dict, tuple]:
    """(markets, {coin: (times, mid)}, books in the format of paper_btc.simulate, (first, last) moment recorded), all on the exchange's clock."""
    ms = {m["condition_id"]: m for m in jl(root, day, hh, "markets") if m.get("kind") in ("month", "year") and m["coin"] in COINS}
    by = {}
    for m in ms.values():
        by.setdefault((m["coin"], m["side"], m["level"]), {})[m["kind"]] = m
    ms = {}
    for v in by.values():
        if len(v) == 2:                                   # the level exists in both events
            a, b = v["month"], v["year"]
            a["twin"], b["twin"] = b["condition_id"], a["condition_id"]
            ms[a["condition_id"]], ms[b["condition_id"]] = a, b
    ids = {}
    for f in root.glob("assets*.jsonl"):
        for line in f.open(encoding="utf-8"):
            x = json.loads(line)
            ids[x["tok"]] = x["token_id"]
    first, second = {m["tokens"][0]: c for c, m in ms.items()}, {m["tokens"][1]: c for c, m in ms.items()}
    cols = ["rt", "ts_ms", "tok", "kind", "side", "price", "size", "best_bid", "best_ask"]
    b = pd.concat([pq.read_table(f, columns=cols).to_pandas() for f in sorted(root.glob(f"{day}/{hh}_book_*.parquet"))], ignore_index=True)
    live = b[b.kind == 0]
    off = float((live.rt - live.ts_ms / 1000).quantile(.05)) - .05 if len(live) else 0.0      # machine clock minus exchange clock
    span = float(b.rt.min()) - off, float(b.rt.max()) - off     # not from ts_ms: the first book of a quiet market carries an old time
    b["token"] = b.tok.map(ids)
    b = b[b.token.isin(first) | b.token.isin(second)].copy()
    b["price"] = b.price.astype(float).round(4)
    tr = b[b.kind == 2].copy()                            # trades on the Yes scale: sell = hits the bids for Yes
    on2 = tr.token.isin(second)
    tr["cid"] = tr.token.map(first).fillna(tr.token.map(second))
    tr["sell"] = (tr.side == 1) ^ on2
    tr["px"] = np.where(on2, 1 - tr.price, tr.price).round(4)
    tr = tr.drop_duplicates(["cid", "ts_ms", "sell", "px", "size"]).sort_values("ts_ms", kind="stable")
    tg = dict(tuple(tr.groupby("cid")))
    books = {}
    for tok, g in b[(b.kind != 2) & b.token.isin(first)].sort_values("ts_ms", kind="stable").groupby("token"):
        c = first[tok]
        d = g[(g.kind == 0) & (g.best_ask > 0)]
        s = g[(g.kind == 1) & (g["size"] > 0)]
        if not len(s):
            continue                                      # queue sizes unknown without one full book
        sb = pd.DataFrame({"b": s[s.side == 0].groupby("ts_ms").price.max(), "a": s[s.side == 1].groupby("ts_ms").price.min()}).dropna()
        top = pd.concat([pd.DataFrame({"t": d.ts_ms.to_numpy(), "b": d.best_bid.to_numpy(float), "a": d.best_ask.to_numpy(float)}),
                         pd.DataFrame({"t": sb.index.to_numpy(), "b": sb.b.to_numpy(), "a": sb.a.to_numpy()})]).sort_values("t", kind="stable")
        if not len(top):
            continue                                      # one side of the book was empty all the time
        lv = {(int(k[0]), float(k[1])): (x.ts_ms.to_numpy() / 1000, x["size"].to_numpy(float)) for k, x in g.groupby(["side", "price"])}
        t = tg.get(c)
        books[c] = dict(bt=top.t.to_numpy() / 1000, bb=top.b.to_numpy().round(4), ba=top.a.to_numpy().round(4), lv=lv, known=float(s.ts_ms.min()) / 1000,
                        tr=[] if t is None else list(zip(t.ts_ms / 1000, t.sell, t.px.astype(float), t["size"].astype(float))))
    sp = pd.DataFrame(jl(root, day, hh, "spot"), columns=["rt", "s", "b", "a"])
    spot = {c: ((x.rt - off).to_numpy(), ((x.b + x.a) / 2).to_numpy(float)) for c, x in sp.groupby("s")}
    print(f"{day}{hh}: machine clock minus exchange clock {off:+.2f} s, {len(books)} markets", flush=True)
    return [m for c, m in ms.items() if c in books], spot, books, span


def at(t: np.ndarray, v: np.ndarray, g: np.ndarray, old: float) -> np.ndarray:
    """Last value known at each time of g, nan when it is older than `old` seconds."""
    i = np.searchsorted(t, g, side="right") - 1
    out = np.where(i >= 0, v[np.maximum(i, 0)], np.nan)
    return np.where((i >= 0) & (g - t[np.maximum(i, 0)] <= old), out, np.nan)


def fair(m: dict, book: dict, spot: tuple, grid: np.ndarray, smooth: int = SMOOTH) -> tuple[np.ndarray, np.ndarray]:
    """(fair price of Yes for quoting, value of a Yes share), one per grid second; only data at least LAG old. After a touch: (nan, 1)."""
    g = grid - LAG
    S = at(*spot, g, 15.0)
    bb, ba = at(book["bt"], book["bb"], g, SNAP_GAP), at(book["bt"], book["ba"], g, SNAP_GAP)
    mid = np.where((ba > bb) & (ba - bb <= MAX_SPREAD), (bb + ba) / 2, np.nan)
    u = np.log(m["level"] / S) if m["side"] == "high" else np.log(S / m["level"])        # distance still to go
    hit = np.maximum.accumulate(np.nan_to_num(u, nan=1.0) <= 0)
    ok = (mid > .004) & (mid < .996) & (u > 1e-5)
    a = np.where(ok, -np.interp(np.where(ok, mid, .5), _P, _Z) / np.where(ok, u, 1.0), 0.0)
    ca, cn = np.concatenate([[0.0], np.cumsum(a)]), np.concatenate([[0], np.cumsum(ok)])
    i = np.arange(1, len(g) + 1)
    j = np.maximum(i - int(smooth / STEP), 0)
    n = cn[i] - cn[j]
    f = np.where((n >= 20) & ~np.isnan(mid) & ~hit & (u > 0), 2 * cdf(-(ca[i] - ca[j]) / np.maximum(n, 1) * np.nan_to_num(u)), np.nan)
    f = np.where((f >= .05) & (f <= .95) & (grid >= book["known"]), f, np.nan)
    return f, np.where(hit, 1.0, mid)


def results(h: Http) -> dict:
    """condition id -> (1.0 or 0.0 for Yes, closing time) of the settled markets."""
    out = {}
    for s in EVENTS:
        for ev in h.get(GAMMA_API + "/events", {"slug": s}, limiter="gamma") or []:
            for m in ev.get("markets") or []:
                p = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                if m.get("closed") and sorted(p) == [0.0, 1.0]:
                    out[(m.get("conditionId") or "").lower()] = (p[0], pd.Timestamp(m.get("closedTime") or m["endDate"]).timestamp())
    return out


def append(f: Path, head: str, rows: list) -> None:
    new = not f.exists()
    with f.open("a", newline="", encoding="utf-8") as g:
        w = csv.writer(g)
        if new:
            w.writerow(head.split(","))
        w.writerows(rows)


def run_hour(key: str, roots: list, out: Path, res: dict) -> None:
    """Replay one hour; the parts of a recorder hand-over one after the other, without overlap."""
    day, hh, d = key[:8], key[8:], out / NAME
    d.mkdir(parents=True, exist_ok=True)
    sf = d / "state.json"
    state = json.loads(sf.read_text()) if sf.exists() else {"started": key, "acc": {}, "val": {}}
    a = int(start_of(key).timestamp())
    parts = [read_hour(r, day, hh) for r in roots if list(r.glob(f"{day}/{hh}_book_*.parquet"))]
    parts = sorted((p for p in parts if p[0] and p[1]), key=lambda p: p[3][0])
    done_to, led, fills, settled = float(a), [], [], []
    for n, (ms, spot, books, span) in enumerate(parts):
        lo = max(done_to, span[0] + 5)
        hi = min(a + 3600, span[1])
        if hi - lo < 60:
            continue
        done_to = hi
        grid = math.ceil(lo) + STEP * np.arange(int((hi - math.ceil(lo)) / STEP))
        F, mv = {}, {}
        for m in ms:
            c = m["condition_id"]
            if c in res:
                m["end_ts"] = min(m["end_ts"], res[c][1])
            F[c], v = fair(m, books[c], spot.get(m["coin"], (np.array([0.0]), np.array([np.nan]))), grid)
            mv[c] = v
            F[c] = np.where(grid < m["end_ts"], F[c], np.nan)
            if (~np.isnan(v)).any():
                state["val"][c] = round(float(v[~np.isnan(v)][-1]), 4)
        info = {m["condition_id"]: m for m in ms}
        for name, prm in ACCOUNTS.items():
            o = state["acc"].get(name, {"cash": BANK, "pos": {}})
            s = {"cash": o["cash"], "pos": {c: list(x) for c, x in o["pos"].items()}}
            for c, x in s["pos"].items():
                if c in res:
                    x[4] = min(x[4], res[c][1])
            # a settled market pays from its closing time on; before that it must not count as settled
            fl, dn = simulate(ms, books, F, grid, {c: r[0] for c, r in res.items() if r[1] < hi}, s, prm, None)
            state["acc"][name] = {"cash": round(s["cash"], 6), "pos": s["pos"]}
            worth = sum(x[0] * v + x[1] * (1 - v) for c, x in s["pos"].items() for v in (state["val"].get(c, .5),))
            q, later = sum(x[5] for x in fl), []
            for c, kind, side, t, px, sh, f0, _ in fl:
                k = min(int((t - grid[0]) / STEP) + 600, len(grid) - 1)
                v = mv[c][k]
                later.append(np.nan if v != v else (v if side == 0 else 1 - v) - px)
                m = info[c]
                fills.append([datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), name, m["coin"], m["side"], m["level"], kind, ("yes", "no")[side],
                              round(px, 4), sh, round(f0, 4), round(later[-1], 4)])
            w = [(x[6] - x[4]) * x[5] for x in fl if x[6] == x[6]]
            w10 = [(z, x[5]) for z, x in zip(later, fl) if z == z]
            led.append([key, name, round(len(grid) * STEP / 3600, 3), len(fl), round(sum(x[4] * x[5] for x in fl), 2), round(100 * sum(w) / q, 2) if q else 0.0,
                        round(100 * sum(z * y for z, y in w10) / sum(y for _, y in w10), 2) if w10 else 0.0, round(q, 1), len(s["pos"]), round(s["cash"], 2),
                        round(worth, 2), round(s["cash"] + worth, 2)])
            settled += [[name, *x] for x in dn]
        print(f"{key} part {n + 1}: {len(ms)} markets, {len(grid) / 60:.0f} min | " + ", ".join(f"{x[1]} {x[3]} fills equity {x[11]}" for x in led[-len(ACCOUNTS):]), flush=True)
    append(d / "ledger.csv", "hour,account,hours,fills,bought_usd,edge_at_fill_c,edge_10min_later_c,shares,open,cash,open_value,equity", led)
    append(d / "fills.csv", "time,account,coin,side,level,market,bought,price,shares,fair,gain_10min", fills)
    append(d / "settled.csv", "account,end,kind,market,yes_left,no_left,pnl", settled)
    state["last"] = key
    sf.write_text(json.dumps(state))
    report(d)


def report(d: Path) -> None:
    l = pd.read_csv(d / "ledger.csv", dtype={"hour": str})
    if not len(l):
        return
    L = [f"# Bitcoin / Ethereum price levels, three paper accounts of ${BANK:g}", "", f"No real orders. Hours {l.hour.min()} to {l.hour.max()} UTC. Rules fixed on 2026-12-22 before any "
         "result (see paper_levels.py). Judge after a week, first by the gain 10 minutes after a fill, then by profit.", "",
         "| Account | Hours | Fills | Bought $ | Profit $ | Worst drop $ | Edge at fill c | 10 min later c | Days up |", "|---|---|---|---|---|---|---|---|---|"]
    for n in ACCOUNTS:
        x = l[l.account == n]
        if len(x):
            e, w = pd.concat([pd.Series([BANK]), x.equity]), x.shares.clip(lower=1e-9)
            day = pd.concat([pd.Series([BANK]), x.groupby(x.hour.str[:8]).equity.last()]).diff().dropna()
            L.append(f"| {n} | {x.hours.sum():.1f} | {x.fills.sum()} | {x.bought_usd.sum():,.0f} | {x.equity.iloc[-1] - BANK:+.2f} | {(e.cummax() - e).max():.2f} | "
                     f"{(x.edge_at_fill_c * w).sum() / w.sum():+.2f} | {(x.edge_10min_later_c * w).sum() / w.sum():+.2f} | {(day > 0).sum()}/{len(day)} |")
    (d / "SCORECARD.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--local")
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--start", default=START)
    ap.add_argument("--max", type=int, default=6)
    a = ap.parse_args()
    out, http, now = Path(a.out).resolve(), Http(), datetime.now(timezone.utc)
    if a.local:
        res = results(http)
        for k in sorted({f.parent.name + f.name[:2] for f in Path(a.local).glob("*/*_book_*.parquet")}):
            run_hour(k, [Path(a.local)], out, res)
        return
    sf = out / NAME / "state.json"
    last = json.loads(sf.read_text()).get("last", "") if sf.exists() else ""
    head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.getenv("GITHUB_TOKEN") else {}
    A, day = {}, start_of(max(a.start, last))
    while day.date() <= now.date():                       # one release a day: lvl-YYYYMMDD
        r = requests.get(f"https://api.github.com/repos/{REPO}/releases/tags/lvl-{day:%Y%m%d}", headers=head, timeout=60)
        if r.status_code != 404:
            r.raise_for_status()
            for x in r.json()["assets"]:
                p = x["name"].removesuffix(".tar").split("_")
                if x["name"].endswith(".tar") and p[0] == "lvl" and len(p) == 4:
                    A.setdefault(p[1] + p[2], []).append((x["name"], x["browser_download_url"]))
        day += timedelta(days=1)
    n, work, res = 0, ROOT / "data" / "levels_work", None
    for key in sorted(k for k in A if k >= a.start and k > last):
        if n >= a.max or now - start_of(key) < timedelta(hours=1, minutes=8):
            break
        res = res if res is not None else results(http)
        shutil.rmtree(work, ignore_errors=True)
        roots = []
        for name, url in A[key]:
            dst = work / name[:-4]
            dst.mkdir(parents=True)
            with requests.get(url, stream=True, timeout=120) as q, open(work / name, "wb") as f:
                q.raise_for_status()
                for c in q.iter_content(1 << 20):
                    f.write(c)
            with tarfile.open(work / name) as z:
                z.extractall(dst, filter="data")
            (work / name).unlink()
            roots.append(dst / "recorder")
        run_hour(key, roots, out, res)
        n += 1
    shutil.rmtree(work, ignore_errors=True)
    print(f"{n} hours replayed", flush=True)


if __name__ == "__main__":
    main()
