"""Replay test of the "small and spread" reward maker (2026-12-23, approved by the user). No real orders, no secrets.

Question: small farmer wallets that win choose small pools and spread over many markets, losers do not (30 days of wallets,
data/state/farmers_1222 on the PC). Does that help our bot? Five accounts of $1,000 replay the same recorded hours; markets are
always chosen from the hour before. Rules fixed before any result:
  ctrl         pools >= $100 a day, 100 shares a side (the rules of paper_pilot1_fix_500)
  small_pools  pools <= $75 a day,  100 shares a side
  min_size     pools >= $100 a day, the pool's minimum size
  spread       pools <= $75 a day,  the pool's minimum size: the declared test
  spread_2back spread, but 2 ticks behind the best (fewer fills, less reward)
The minimum-size accounts skip pools with a minimum above 50 shares, hold at most $50 per event and $100 per subject, and bid on at
most $100 per event. All: no live-data markets, cash limit, stop adding at 50% of the bankroll, pairing side 1 tick closer.
Pass: spread ends above ctrl AND above 0 with pessimistic rewards, sold at the recorded book, in both halves of the hours.

  python small_spread.py rank I N    rank every market of each N-th hour (I = 0..N-1) into spread_test/rank
  python small_spread.py replay      replay all accounts in order; needs all rankings
  python small_spread.py summary     spread_test/SUMMARY.md

SPREAD_SET=sizes (asked by the user before the first result was known) replays only ctrl and spread at $1,000, $2,000, $5,000 and
$10,000 into spread_test_sizes. The stock and bid limits grow with the bankroll (the same shares of it), the order size does not, so a
larger account spreads over more markets."""
import csv, gzip, json, os, shutil, subprocess, sys, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np

import paper_edge as pe

ROOT = Path(__file__).resolve().parent
SIZES = os.getenv("SPREAD_SET") == "sizes"
OUT, WORK = ROOT / ("spread_test_sizes" if SIZES else "spread_test"), Path(os.getenv("SPREAD_WORK") or ROOT / "data" / "spread_work")
RANK = ROOT / "spread_test" / "rank"
FIRST, LAST = "2026122115", "2026122314"
SMALL, BIG = 75.0, 100.0


def rules(pools: str, small: bool, bank: int = 1000, extra: str = "") -> tuple:
    s = f"guard_usd={bank // 2};stop_add=true;exit_ticks=1"
    if small:
        s += f";inv_cap=60;event_cap_usd={bank // 20};cluster_cap_usd={bank // 10}"
    return pools, small, s + extra, bank, "ctrl" if bank == 1000 and not SIZES else f"ctrl_{bank // 1000}k"


ACCOUNTS = {"ctrl": rules("big", False), "small_pools": rules("small", False), "min_size": rules("big", True),
            "spread": rules("small", True), "spread_2back": rules("small", True, extra=";ticks_back=2")}
if SIZES:
    ACCOUNTS = {f"{n}_{b // 1000}k": rules(p, m, b) for b in (1000, 2000, 5000, 10000) for n, p, m in (("ctrl", "big", False), ("spread", "small", True))}
pe.near_edge = lambda tokens, s: {t: 0.0 for t in tokens}     # build() then keeps every market without live data


def hours() -> dict:
    a = pe.assets()
    return {k: a[k] for k in sorted(a) if FIRST <= k <= LAST and a[k].get("rwd") and a[k].get("rws")}


def held() -> set:
    return {t for f in OUT.glob("*/bankroll_*/state.json") for t in json.loads(f.read_text())["pos"]}


def _sim(args) -> dict:
    """token -> [reward per $ at 100 shares, capital at 100 shares, reward per $ at the minimum size]"""
    root, k, tokens = args
    from dataclasses import replace
    from rn1bot.bookfills import load, load_meta
    from rn1bot.mmsim import simulate
    from rn1bot.paper_rewards import VARIANTS, _ranking
    comp, meta = load_meta(root, only=k)
    rec = load(root, only=k, keep_tokens=set(tokens) | {comp[t] for t in tokens if t in comp}, extras=False, markets=(comp, meta))
    full = _ranking(simulate(rec, VARIANTS["base"], tokens=set(tokens))[0])
    small = _ranking(simulate(rec, replace(VARIANTS["base"], size=5), tokens=set(tokens))[0])
    return {t: [v["y"], v["capital"], small.get(t, {"y": 0.0})["y"]] for t, v in full.items()}


def build(key: str, jobs: dict, keep: set) -> Path:
    shutil.rmtree(WORK, ignore_errors=True)
    (WORK / "src").mkdir(parents=True)
    pe.build(key, jobs, WORK, keep)
    return WORK / "rec" / key / "recorder"


def markets(root: Path, key: str) -> dict:
    with gzip.open(root / key[:8] / f"{key[8:]}_markets.jsonl.gz", "rt", encoding="utf-8") as f:
        return {m["tokens"][0]: m for m in map(json.loads, f)}


def rank(i: int, n: int) -> None:
    for key, jobs in list(hours().items())[i::n]:
        t0 = time.time()
        root = build(key, jobs, set())
        ms = {t: m for t, m in markets(root, key).items()
              if 0 < float(m.get("rate_per_day") or 0) <= SMALL or float(m.get("rate_per_day") or 0) >= BIG}
        w = os.cpu_count() or 1
        toks = sorted(ms)
        with ProcessPoolExecutor(w) as ex:
            parts = list(ex.map(_sim, [(root, f"{key[:8]}/{key[8:]}", toks[j::w * 3]) for j in range(w * 3)]))
        r = {t: v + [float(ms[t]["rate_per_day"])] for p in parts for t, v in p.items()}
        RANK.mkdir(parents=True, exist_ok=True)
        (RANK / f"{key}.json").write_text(json.dumps(r))
        print(f"{key}: {len(ms)} markets, {len(r)} ranked, {time.time() - t0:.0f} s", flush=True)


def _account(name: str, key: str) -> None:
    pools, small, sets, bank, _ = ACCOUNTS[name]
    k = f"{key[:8]}/{key[8:]}"
    r = json.loads((RANK / f"{key}.json").read_text())
    d = WORK / f"rank_{name}"
    d.mkdir()
    (d / "ranking_hist.json").write_text(json.dumps({f"{key}:{k}": {t: {"y": v[2] if small else v[0], "capital": v[1]} for t, v in r.items()
                                                                  if (v[3] <= SMALL if pools == "small" else v[3] >= BIG)}}))
    env = {**os.environ, "RN1_ROOT": str(ROOT), "PYTHONHASHSEED": "0", "PAPER_REC_DIR": str(WORK / "rec"), "PAPER_DIR": str(OUT / name),
           "PAPER_VARIANT": "safe_min" if small else "ev_cap300_cl400_safe", "PAPER_BANKROLL": str(bank), "PAPER_MIN_RATE": "0",
           "PAPER_CASH_LIMIT": "1", "PAPER_EXIT_UNREC_H": "2", "PAPER_RANK_FROM": str(d), "PAPER_SET": sets}
    code = "import rn1bot.paper_rewards as p; p.SMALL_EVENT_CAP = 0.10; p.SMALL_MAX_MIN_SIZE = 50.0; p.run()"
    p = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=env, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{name} {key}: {p.stderr[-2000:]}")
    (OUT / name / "ranking_hist.json").unlink(missing_ok=True)


def replay() -> None:
    for key, jobs in hours().items():
        t0 = time.time()
        build(key, jobs, held())
        with ThreadPoolExecutor(os.cpu_count() or 1) as ex:
            list(ex.map(lambda a: _account(a, key), ACCOUNTS))
        print(f"{key} replayed, {time.time() - t0:.0f} s", flush=True)
    shutil.rmtree(WORK, ignore_errors=True)


def _dir(a: str) -> Path:
    return OUT / a / f"bankroll_{ACCOUNTS[a][3] / 1000:g}k"


def summary() -> None:
    import pandas as pd
    led = {a: pd.read_csv(_dir(a) / "ledger.csv", dtype={"hour": str}).set_index("hour") for a in ACCOUNTS}
    allh = sorted(set().union(*(set(x.index) for x in led.values())))
    half, rng = allh[len(allh) // 2], np.random.default_rng(1)

    def series(a):      # hourly change of the account if sold at the recorded book, normal and pessimistic rewards
        x = led[a].reindex(allh)
        gap = (x.inventory_liq - x.inventory_usd).ffill().fillna(0.0)
        d = gap.diff().fillna(gap)
        return x.net.fillna(0) + d, x.net_pes.fillna(0) + d

    def err(v):         # standard error from 6-hour blocks
        b = [v.iloc[i:i + 6].sum() for i in range(0, len(v), 6)]
        return float(np.std(rng.choice(b, (4000, len(b))).sum(1)))
    o = [f"# Small and spread: replay", "", f"{len(allh)} hours, {allh[0]} to {allh[-1]} UTC. No real orders. Rules: small_spread.py.", "",
         "| Account | Markets an hour | Fills | Reward $ | Pessimistic reward $ | Fill result $ | Net if sold $ | Net, % of deposit a day | Pessimistic $ (error) | First half | Second half | Worst drop $ | Worst market $ | Stock at end $ |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    ser = {a: series(a) for a in ACCOUNTS}
    for a, x in led.items():
        n, p = ser[a]
        c = p.cumsum()
        m = pd.read_csv(_dir(a) / "markets.csv").groupby("question").net.sum()
        o.append(f"| {a} | {x.markets.mean():.0f} | {x.fills.sum()} | {x.reward.sum():.2f} | {x.reward_pes.sum():.2f} | {x.fill_pnl.sum():.2f} | {n.sum():.2f} | {n.sum() / ACCOUNTS[a][3] / len(allh) * 2400:.2f}% | "
                 f"{p.sum():.2f} ({err(p):.0f}) | {p[p.index < half].sum():.2f} | {p[p.index >= half].sum():.2f} | {(c.cummax().clip(lower=0) - c).max():.2f} | {m.min():.2f} | {x.inventory_usd.iloc[-1]:.0f} |")
    o += ["", "Pessimistic result minus the control of the same size (error):", ""]
    for a in [x for x in ACCOUNTS if x != ACCOUNTS[x][4]]:
        d = ser[a][1] - ser[ACCOUNTS[a][4]][1]
        o.append(f"- {a}: {d.sum():+.2f} ({err(d):.0f})")
    (OUT / "SUMMARY.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("\n".join(o))


if __name__ == "__main__":
    {"rank": lambda: rank(int(sys.argv[2]), int(sys.argv[3])), "replay": replay, "summary": summary}[sys.argv[1]]()
