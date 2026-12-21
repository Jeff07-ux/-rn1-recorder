"""Idea 4 (user approved 2026-12-21): fair price from the whole event. In a neg-risk event (mutually exclusive
outcomes, 3+), the YES prices should add up to $1. Fair price of an outcome = its price / S, where S = sum of all the
outcome prices; dev = price - fair. dev >= X: YES looks rich, so our bid (buys YES) sits 1 tick further back;
dev <= -X: our ask sits back. Prices = 1-minute history of every outcome (Data API /v2/prices-history, public).
A minute's value acts from 60 s after its stamp, so nothing later is used.
Writes lean_<X>c.json for PAPER_LEAN_FILE and prints whether dev predicts the next 30 / 120 minutes.
Research copy: the paths are those of the local research layout (recorded hours, replay outputs), and the
replay result was negative (pilot1 $209-237 and pilot2 $242-250 against $244 / $250), so no account uses it."""
import gzip, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, "D:/test/rn1")
from rn1bot.http import DATA_API, GAMMA_API, Http

X = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01
D = Path(__file__).parent
S0 = Path("D:/test/rn1/data/state")
W0, W1 = 1797548400 - 3600, 1797732000 + 3600
meta = {}
for f in sorted(Path("D:/test/rn1/data/recorder_gh/rewards").glob("*/recorder/2026121[789]/*_markets.jsonl.gz")) + \
        sorted(Path("D:/test/rn1/data/recorder_gh/rewards").glob("*/recorder/20261220/0[01]_markets.jsonl.gz")):
    for line in gzip.open(f, "rt", encoding="utf8"):
        m = json.loads(line)
        if m.get("tokens"):
            meta[str(m["tokens"][0])] = m.get("event_slug")
quoted = set()
for acc in ["fills_1220/k5_base/bankroll_5k", "sweep_1220/p1fix_500/bankroll_0.5k", "fills_1220/p2_base/bankroll_1k",
            "fills_1220/p1_fav1/bankroll_0.5k", "fills_1220/p2_fav1/bankroll_1k", "fills_1220/k5_fav1/bankroll_5k"]:
    f = S0 / acc / "markets.csv"
    if f.exists():
        quoted |= set(pd.read_csv(f, dtype={"token": str}).token)
nr = json.loads((S0 / "basket_1220/negrisk.json").read_text())
http = Http()
evs = sorted({meta[t] for t in quoted if meta.get(t)})
for e in [e for e in evs if e not in nr]:
    b = http.get(GAMMA_API + "/events", {"slug": e}, limiter="gamma")
    b = b[0] if isinstance(b, list) and b else {}
    nr[e] = {"neg": bool(b.get("negRisk")), "n": len(b.get("markets") or [])}
(S0 / "basket_1220/negrisk.json").write_text(json.dumps(nr))
evs = [e for e in evs if nr[e]["neg"] and nr[e]["n"] >= 3]
cache = D / "basket_events.json"
evtok = json.loads(cache.read_text()) if cache.exists() else {}
for e in [e for e in evs if e not in evtok]:
    b = http.get(GAMMA_API + "/events", {"slug": e}, limiter="gamma")
    b = b[0] if isinstance(b, list) and b else {}
    toks = []
    for m in b.get("markets") or []:
        ids = m.get("clobTokenIds")
        ids = json.loads(ids) if isinstance(ids, str) else ids
        if ids:
            toks.append(str(ids[0]))
    evtok[e] = toks
cache.write_text(json.dumps(evtok))
alltok = sorted({t for e in evs for t in evtok[e]})
print(f"{len(quoted)} quoted markets, {len(evs)} neg-risk events among them, {len(alltok)} outcome tokens")
PH = D / "ph"
PH.mkdir(exist_ok=True)


def one(t):
    f = PH / f"{t}.json"
    if f.exists():
        return
    try:
        r = http.get(DATA_API + "/v2/prices-history", {"token_id": t, "start": W0, "end": W1, "bucket_seconds": 60,
                                                        "limit": 10000}, limiter="prices")
        f.write_text(json.dumps([(x["timestamp"], x["price"]) for x in r.get("data") or []]))
    except Exception as ex:  # noqa: BLE001
        print("history failed", t, ex)


with ThreadPoolExecutor(6) as ex:
    list(ex.map(one, alltok))
grid = np.arange(W0, W1, 60)
rows, lean = [], {}
for e in evs:
    ser = {}
    for t in evtok[e]:
        f = PH / f"{t}.json"
        d = json.loads(f.read_text()) if f.exists() else []
        if d:
            s = pd.Series([p for _, p in d], index=[a for a, _ in d]).groupby(level=0).last()
            ser[t] = s.reindex(grid, method="ffill")
    if len(ser) < len(evtok[e]) or not ser:
        continue
    P = pd.DataFrame(ser)
    S = P.sum(axis=1, min_count=len(ser))
    dev = P.sub(P.div(S, axis=0))
    for t in [t for t in P.columns if t in quoted]:
        f30, f120 = P[t].shift(-30) - P[t], P[t].shift(-120) - P[t]
        rows.append(pd.DataFrame({"ev": e, "t": t, "dev": dev[t], "S": S, "f30": f30, "f120": f120}))
        rich = (dev[t] >= X).to_numpy()
        cheap = (dev[t] <= -X).to_numpy()
        lean[t] = {}
        for side, mask in (("bid", rich), ("ask", cheap)):
            w = [[int(g + 60) * 1000, int(g + 120) * 1000] for g in grid[mask]]
            if w:
                lean[t][side] = w
r = pd.concat(rows).dropna()
print(f"{r.ev.nunique()} events with every outcome priced, {r.t.nunique()} quoted outcomes, {len(r)} minute rows")
print("S quantiles:", r.S.quantile([.05, .25, .5, .75, .95]).round(3).to_dict())
r["db"] = pd.cut(r.dev, [-1, -.03, -.01, -.003, .003, .01, .03, 1])
print("\nnext move (cents) of the outcome by its deviation from the event-implied fair price:")
print(r.groupby("db", observed=True).agg(minutes=("f30", "size"), outcomes=("t", "nunique"), f30_c=("f30", lambda s: 100 * s.mean()),
                                         f120_c=("f120", lambda s: 100 * s.mean())).round(3).to_string())
print("corr(dev, 30 min move)", round(r.dev.corr(r.f30), 3), " corr(dev, 120 min move)", round(r.dev.corr(r.f120), 3))
lean = {t: v for t, v in lean.items() if v}
(D / f"lean_{X * 100:g}c.json").write_text(json.dumps(lean))
print(f"lean file: {len(lean)} tokens, bid-lean minutes {sum(len(v.get('bid', [])) for v in lean.values())}, "
      f"ask-lean minutes {sum(len(v.get('ask', [])) for v in lean.values())}")
