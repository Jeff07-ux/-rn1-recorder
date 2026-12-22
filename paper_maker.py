"""Paper test of a maker like Vollacill / ComTruise in the Bitcoin and Ethereum price-level markets (2026-12-22). Paper only: no real orders, no secrets.

Their fills of 2026-12-22 sat about 0.35-0.5c from the mid, so this one joins the best bid and the best ask instead of waiting 2-3c away.
Markets: every recorded "dip to / reach $X" market (day, week, month, year). Fair price: paper_levels.fair (book mid as implied volatility over 5 minutes,
priced again with live Binance). Quotes: best bid / ask, but never closer than `edge` to the fair price; fair shifts by `skew` per 20 shares held.
An order that gets closer than half of `edge` to the fair price is cancelled. Prices are seen `lag` s late, every order and cancel takes `delay` s more.
Fills: recorded trades only, behind the displayed queue (the rule of paper_btc.simulate). Makers pay no fee; the maker rebate is reported apart.
Accounts below were fixed before any result. A first replay on this PC covered 2026-12-22 03:51 to 10:59 UTC; the forward test on GitHub starts at START.
Usage: python paper_maker.py hourly [--out DIR] [--start YYYYMMDDHH] [--max N]        new recorded hours, state in DIR/paper_maker
       python paper_maker.py prep PART_DIR... --out DIR, then run ACCOUNT --out DIR    replay on this PC"""
import argparse, json, math, os, pickle, shutil, tarfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import requests

import paper_levels as P
from paper_btc import level
from rn1bot.bookfills import REPO
from rn1bot.http import GAMMA_API, Http

NAME, START = "paper_maker", "2026122213"
BANK, STEP, STOP = 500.0, .5, 3600.0                      # STOP: no quotes in the last hour of a market
BASE = dict(edge=.0025, lag=.3, delay=.5, size=20.0, max_net=60.0, skew=.0025, kinds=("day", "week", "month", "year"))
ACCOUNTS = {"main": BASE, "slow_5s": dict(BASE, lag=3.0, delay=2.0), "edge_1c": dict(BASE, edge=.01), "day_week": dict(BASE, kinds=("day", "week"))}
MARKS = (10, 60, 600)
LEDGER = "hour hours fills bought cash equity_mid equity_sold".split()
FILLS = ["hour", "t", "coin", "kind", "dir", "level", "cid", "side", "px", "sh", "before", *[f"g{z}" for z in MARKS], "rebate"]


def read_part(root: Path, day: str, hh: str) -> dict:
    """One recorded part of an hour: markets, spot, books in the format of paper_btc.level, span; all on the exchange's clock."""
    ms = {m["condition_id"]: m for m in P.jl(root, day, hh, "markets") if m.get("kind")}
    ids = {}
    for f in root.glob("assets*.jsonl"):
        for line in f.open(encoding="utf-8"):
            x = json.loads(line)
            ids[x["tok"]] = x["token_id"]
    first, second = {m["tokens"][0]: c for c, m in ms.items()}, {m["tokens"][1]: c for c, m in ms.items()}
    cols = ["rt", "ts_ms", "tok", "kind", "side", "price", "size", "best_bid", "best_ask"]
    b = pd.concat([pq.read_table(f, columns=cols).to_pandas() for f in sorted(root.glob(f"{day}/{hh}_book_*.parquet"))], ignore_index=True)
    live = b[b.kind == 0]
    off = float((live.rt - live.ts_ms / 1000).quantile(.05)) - .05
    span = float(b.rt.min()) - off, float(b.rt.max()) - off
    b["token"] = b.tok.map(ids)
    b["price"] = b.price.astype(float).round(4)
    tr = b[b.kind == 2].copy()                            # trades on the Yes scale: sell = hits the bids for Yes
    on2 = tr.token.isin(second)
    tr["cid"] = tr.token.map(first).fillna(tr.token.map(second))
    tr["sell"] = (tr.side == 1) ^ on2
    tr["px"] = np.where(on2, 1 - tr.price, tr.price).round(4)
    tr = tr[tr.cid.notna()].drop_duplicates(["cid", "ts_ms", "sell", "px", "size"]).sort_values("ts_ms", kind="stable")
    tg, books = dict(tuple(tr.groupby("cid"))), {}
    for tok, g in b[(b.kind != 2) & b.token.isin(first)].sort_values("ts_ms", kind="stable").groupby("token"):
        c, d, s = first[tok], g[(g.kind == 0) & (g.best_ask > 0)], g[(g.kind == 1) & (g["size"] > 0)]
        if not len(s):
            continue                                      # queue sizes unknown without one full book
        sb = pd.DataFrame({"b": s[s.side == 0].groupby("ts_ms").price.max(), "a": s[s.side == 1].groupby("ts_ms").price.min()}).dropna()
        top = pd.concat([pd.DataFrame({"t": d.ts_ms.to_numpy(), "b": d.best_bid.to_numpy(float), "a": d.best_ask.to_numpy(float)}),
                         pd.DataFrame({"t": sb.index.to_numpy(), "b": sb.b.to_numpy(), "a": sb.a.to_numpy()})]).sort_values("t", kind="stable")
        if not len(top):
            continue
        t = tg.get(c)
        books[c] = dict(bt=top.t.to_numpy() / 1000, bb=top.b.to_numpy().round(4), ba=top.a.to_numpy().round(4), known=float(s.ts_ms.min()) / 1000,
                        lv={(int(k[0]), float(k[1])): (x.ts_ms.to_numpy() / 1000, x["size"].to_numpy(float)) for k, x in g.groupby(["side", "price"])},
                        tr=[] if t is None else list(zip(t.ts_ms / 1000, t.sell, t.px.astype(float), t["size"].astype(float))))
    sp = pd.DataFrame(P.jl(root, day, hh, "spot"), columns=["rt", "s", "b", "a"])
    spot = {c: ((x.rt - off).to_numpy(), ((x.b + x.a) / 2).to_numpy(float)) for c, x in sp.groupby("s")}
    return dict(key=day + hh, ms=[m for c, m in ms.items() if c in books], books=books, spot=spot, span=span)


def simulate(ms: list, books: dict, F: dict, grid: np.ndarray, st: dict, prm: dict, res: dict) -> list:
    """One part for one account. st = {"cash", "pos": {cid: [yes, no, cost]}}, res = {cid: (winner, closing time)}.
    Returns fills [cid, side, time, price paid, shares]; side 0 buys Yes at the bid, side 1 buys No through the ask."""
    pos, fills = st["pos"], []
    tick = {m["condition_id"]: float(m.get("tick") or .01) for m in ms}
    M = [m["condition_id"] for m in ms if m["condition_id"] in F]
    fair = {c: F[c].tolist() for c in M}
    seen = {c: np.searchsorted(books[c]["bt"], grid - prm["lag"], side="right") - 1 for c in M}
    O, ptr = {c: ([], []) for c in M}, {c: 0 for c in M}  # orders per side: [price, left, ahead, active from, cancelled at]
    size, cap, edge, delay = prm["size"], prm["max_net"], prm["edge"], prm["delay"]
    cost = lambda side, p: p if side == 0 else 1 - p
    for k, t in enumerate(grid.tolist()):
        if k % 60 == 0:
            for c in [c for c in pos if c in res and res[c][1] <= t]:
                y, n, _ = pos.pop(c)
                st["cash"] += y * res[c][0] + n * (1 - res[c][0])
        for c in M:
            f, od, b = fair[c][k], O[c], books[c]
            tr, i = b["tr"], ptr[c]
            while i < len(tr) and tr[i][0] <= t:          # 1. trades since the last step
                tt, sell, px, q = tr[i]
                i += 1
                side = 0 if sell else 1
                for o in od[side]:
                    if not o[3] <= tt < o[4] or o[1] <= 0:
                        continue
                    if o[2] is None:
                        o[2] = level(b, side, o[0], o[3])
                    d = (o[0] - px) if side == 0 else (px - o[0])
                    if d < -1e-9:
                        continue
                    if d > 1e-9:
                        x = min(o[1], q)
                    else:
                        o[2] = min(o[2], level(b, side, o[0], tt - .001))
                        x = min(o[1], max(q - o[2], 0.0))
                        o[2] = max(o[2] - q, 0.0)
                    pc, p = cost(side, o[0]), pos.get(c)
                    x = min(x, (p[1 - side] if p else 0.0) + max(st["cash"], 0.0) / pc)      # closing shares are free, new ones need cash
                    x = math.floor(x * 100 + 1e-6) / 100
                    if x <= 0:
                        continue
                    o[1] -= x
                    p = pos.setdefault(c, [0.0, 0.0, 0.0])
                    p[side] += x
                    p[2] += pc * x
                    st["cash"] -= pc * x
                    z = min(p[0], p[1])
                    if z > 0:                             # Yes + No = $1
                        p[0] -= z; p[1] -= z; p[2] -= z
                        st["cash"] += z
                    fills.append([c, side, tt, round(pc, 4), x])
            ptr[c] = i
            if f != f and not od[0] and not od[1]:
                continue
            j = seen[c][k]                                # 2. decide on what was visible `lag` ago
            bb, ba = (float(b["bb"][j]), float(b["ba"][j])) if j >= 0 else (0.0, 0.0)
            p, tk = pos.get(c), tick[c]
            net = p[0] - p[1] if p else 0.0
            e = f - prm["skew"] * net / 20
            for side in (0, 1):
                od[side][:] = [o for o in od[side] if o[1] > 1e-9 and o[4] > t]
                want = None
                if f == f and 0 < bb < ba:
                    x = min(bb, math.floor((e - edge) / tk + 1e-6) * tk) if side == 0 else max(ba, math.ceil((e + edge) / tk - 1e-6) * tk)
                    if .02 <= x <= .98 and (net if side == 0 else -net) + size <= cap + 1e-9:
                        want = round(x, 4)
                cur = next((o for o in od[side] if o[4] == math.inf), None)
                if cur is not None:
                    room = (e - cur[0]) if side == 0 else (cur[0] - e)
                    behind = 0 if want is None else (want - cur[0]) if side == 0 else (cur[0] - want)
                    if want is not None and room >= edge / 2 and behind <= max(.003, tk) + 1e-9:
                        continue                          # still safe and near the front: keep the place in the queue
                    cur[4] = t + delay
                    continue                              # the next order goes in once the cancel has landed
                if want is None or od[side]:
                    continue
                other = p[1 - side] if p else 0.0
                if cost(side, want) * max(size - other, 0) > st["cash"] + 1e-9:
                    continue
                ta = t + delay
                jj = np.searchsorted(b["bt"], ta, side="right") - 1
                if (side == 0 and b["ba"][jj] <= want + 1e-9) or (side == 1 and b["bb"][jj] >= want - 1e-9):
                    continue                              # post-only
                od[side].append([want, size, None, ta, math.inf])
    return fills


def top_at(b: dict, t: float) -> tuple:
    i = np.searchsorted(b["bt"], t, side="right") - 1
    return (float(b["bb"][i]), float(b["ba"][i])) if i >= 0 and b["bb"][i] < b["ba"][i] else (np.nan, np.nan)


def play(d: dict, prm: dict, st: dict, res: dict, last: dict, done_to: float) -> tuple | None:
    """One recorded part for one account: (ledger row, fill rows, end of the part). Updates st and last (best bid, best ask per market); None when the part is too short."""
    lo, hi = max(done_to, d["span"][0] + 5), d["span"][1]
    if hi - lo < 60:
        return None
    fills, grid = [], math.ceil(lo) + STEP * np.arange(int((hi - math.ceil(lo)) / STEP))
    F, V, info = {}, {}, {m["condition_id"]: m for m in d["ms"]}
    for c, m in info.items():
        fv, v = P.fair(m, d["books"][c], d["spot"].get(m["coin"], (np.array([0.0]), np.array([np.nan]))), grid + P.LAG - prm["lag"], int(P.SMOOTH * P.STEP / STEP))
        V[c] = v
        if m["kind"] in prm["kinds"]:
            F[c] = np.where(grid < min(m["end_ts"], res.get(c, (0, math.inf))[1]) - STOP, fv, np.nan)
        bb, ba = top_at(d["books"][c], hi)
        last[c] = (1.0, 1.0) if v[-1] == 1 else (bb, ba) if bb == bb else last.get(c, (np.nan, np.nan))
    fl = simulate(d["ms"], d["books"], F, grid, st, prm, res)
    for c, side, t, pc, x in fl:
        m, r = info[c], []
        for z in (-5, *MARKS):
            if t + z > hi:
                r.append(np.nan)
                continue
            a, b = top_at(d["books"][c], t + z)
            mid = 1.0 if z > 0 and V[c][min(int((t + z - grid[0]) / STEP), len(grid) - 1)] == 1 else (a + b) / 2
            r.append(((mid if side == 0 else 1 - mid) - pc) * 100)
        fee = m.get("fee_schedule") or {}
        fills.append([d["key"], t, m["coin"], m["kind"], m["side"], m["level"], c, side, pc, x, *r, fee.get("rate", 0) * fee.get("rebateRate", 0) * pc * (1 - pc) * x])
    mid = sell = 0.0
    for c, (y, n, co) in st["pos"].items():
        bb, ba = last.get(c, (np.nan, np.nan))
        mid += co if bb != bb else y * (bb + ba) / 2 + n * (1 - (bb + ba) / 2)
        sell += co if bb != bb else y * bb + n * (1 - ba)
    return [d["key"], len(grid) * STEP / 3600, len(fl), round(sum(x[3] * x[4] for x in fl), 2), round(st["cash"], 2), round(st["cash"] + mid, 2), round(st["cash"] + sell, 2)], fills, hi


def run(name: str, out: Path) -> None:
    st, res = {"cash": BANK, "pos": {}}, pickle.loads((out / "results.pkl").read_bytes())
    fills, led, last, done_to = [], [], {}, 0.0
    for f in sorted((out / "prep").glob("*.pkl")):
        r = play(pickle.loads(f.read_bytes()), ACCOUNTS[name], st, res, last, done_to)
        if r is None:
            continue
        led.append(r[0])
        fills += r[1]
        done_to = r[2]
        print(name, *led[-1], flush=True)
    pd.DataFrame(led, columns=LEDGER).to_csv(out / f"ledger_{name}.csv", index=False)
    pd.DataFrame(fills, columns=FILLS).to_csv(out / f"fills_{name}.csv", index=False)


def results(h: Http, slugs: set) -> dict:
    """condition id -> (1.0 or 0.0 for Yes, closing time) of the settled markets of these events."""
    out = {}
    for s in sorted(slugs):
        for ev in h.get(GAMMA_API + "/events", {"slug": s}, limiter="gamma") or []:
            for m in ev.get("markets") or []:
                p = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                if m.get("closed") and sorted(p) == [0.0, 1.0]:
                    out[(m.get("conditionId") or "").lower()] = (p[0], pd.Timestamp(m.get("closedTime") or m["endDate"]).timestamp())
    return out


def run_hour(parts: list, out: Path, http: Http) -> None:
    """All accounts through the parts of one hour; the state is written once, after every account has finished."""
    d = out / NAME
    d.mkdir(parents=True, exist_ok=True)
    sf = d / "state.json"
    S = json.loads(sf.read_text()) if sf.exists() else {"started": parts[0]["key"], "done_to": 0.0, "acc": {}, "last": {}, "event": {}}
    S["event"] |= {m["condition_id"]: m["event_slug"] for p in parts for m in p["ms"]}
    held = {c for a in S["acc"].values() for c in a["pos"]}
    res = results(http, {S["event"][c] for c in held if c in S["event"]} | {m["event_slug"] for p in parts for m in p["ms"]})
    led, fills, done, last = [], [], S["done_to"], {}
    for name, prm in ACCOUNTS.items():
        st, last, done = S["acc"].setdefault(name, {"cash": BANK, "pos": {}}), {c: tuple(v) for c, v in S["last"].items()}, S["done_to"]
        for p in parts:
            r = play(p, prm, st, res, last, done)
            if r is None:
                continue
            done = r[2]
            led.append([name, *r[0]])
            fills += [[name, *x] for x in r[1]]
            print(name, *r[0], flush=True)
    keep = {c for a in S["acc"].values() for c in a["pos"]} | {m["condition_id"] for m in parts[-1]["ms"]}
    S |= {"done_to": done, "last": {c: v for c, v in last.items() if c in keep and v[0] == v[0]}, "event": {c: v for c, v in S["event"].items() if c in keep}, "hour": parts[-1]["key"]}
    P.append(d / "ledger.csv", ",".join(["account", *LEDGER]), led)
    P.append(d / "fills.csv", ",".join(["account", *FILLS]), [[round(v, 4) if isinstance(v, float) else v for v in x] for x in fills])
    sf.write_text(json.dumps(S))
    report(d)


def report(d: Path) -> None:
    l, f = (pd.read_csv(d / x, dtype={"hour": str}) for x in ("ledger.csv", "fills.csv"))
    if not len(l):
        return
    L = [f"# Maker at the best bid and ask, {len(ACCOUNTS)} paper accounts of ${BANK:g}", "", f"No real orders. Hours {l.hour.min()} to {l.hour.max()} UTC. Rules fixed on 2026-12-22 (paper_maker.py). "
         "Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Rebates are not in the profit.", "",
         "| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Worst drop $ | 10 s c | 60 s c | 10 min c | Rebate $ |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for n in ACCOUNTS:
        x, y = l[l.account == n], f[f.account == n]
        if not len(x):
            continue
        e, g = pd.concat([pd.Series([BANK]), x.equity_sold]), []
        for z in MARKS:                                   # mean per share; error from the spread between hour and market groups
            q = y[y[f"g{z}"].notna()]
            if not len(q):
                g.append("-")
                continue
            m = (q[f"g{z}"] * q.sh).sum() / q.sh.sum()
            u = ((q[f"g{z}"] - m) * q.sh).groupby([q.hour, q.cid]).sum()
            g.append(f"{m:+.2f} ({math.sqrt((u ** 2).sum()) / q.sh.sum():.2f})")
        L.append(f"| {n} | {x.hours.sum():.1f} | {x.fills.sum()} | {x.bought.sum():,.0f} | {x.equity_sold.iloc[-1] - BANK:+.2f} | {x.equity_mid.iloc[-1] - BANK:+.2f} | {(e.cummax() - e).max():.2f} | "
                 + " | ".join(g) + f" | {y.rebate.sum():.2f} |")
    (d / "SCORECARD.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def hourly(out: Path, start: str, most: int) -> None:
    """Replay the recorded hours that are new since the last run (releases lvl-YYYYMMDD of record-levels)."""
    now, sf = datetime.now(timezone.utc), out / NAME / "state.json"
    last = json.loads(sf.read_text())["hour"] if sf.exists() else ""
    head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.getenv("GITHUB_TOKEN") else {}
    A, day = {}, P.start_of(max(start, last))
    while day.date() <= now.date():
        r = requests.get(f"https://api.github.com/repos/{REPO}/releases/tags/lvl-{day:%Y%m%d}", headers=head, timeout=60)
        if r.status_code != 404:
            r.raise_for_status()
            for x in r.json()["assets"]:
                p = x["name"].removesuffix(".tar").split("_")
                if x["name"].endswith(".tar") and p[0] == "lvl" and len(p) == 4:
                    A.setdefault(p[1] + p[2], []).append((x["name"], x["browser_download_url"]))
        day += timedelta(days=1)
    n, http, work = 0, Http(), P.ROOT / "data" / "maker_work"
    for key in sorted(k for k in A if k >= start and k > last):
        if n >= most or now - P.start_of(key) < timedelta(hours=1, minutes=8):      # a recorder hand-over may still be uploading
            break
        shutil.rmtree(work, ignore_errors=True)
        parts = []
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
            if list((dst / "recorder").glob(f"{key[:8]}/{key[8:]}_book_*.parquet")):
                parts.append(read_part(dst / "recorder", key[:8], key[8:]))
        if parts:
            run_hour(sorted(parts, key=lambda p: p["span"][0]), out, http)
            n += 1
    shutil.rmtree(work, ignore_errors=True)
    print(f"{n} hours replayed", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["prep", "run", "hourly"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--out", type=Path, default=P.ROOT)
    ap.add_argument("--start", default=START)
    ap.add_argument("--max", type=int, default=6)
    a = ap.parse_args()
    if a.what == "hourly":
        return hourly(a.out.resolve(), a.start, a.max)
    (a.out / "prep").mkdir(parents=True, exist_ok=True)
    if a.what == "run":
        return run(a.args[0], a.out)
    for x in map(Path, a.args):
        _, day, hh, n = x.name.split("_")
        d = read_part(x / "recorder", day, hh)
        (a.out / "prep" / f"{day}{hh}_{n}.pkl").write_bytes(pickle.dumps(d))
        print(d["key"], len(d["ms"]), "markets", sum(len(b["tr"]) for b in d["books"].values()), "trades", flush=True)


if __name__ == "__main__":
    main()
