"""Backtest of one frozen rule (2026-12-23, asked by the user). No real orders, no secrets.

Rule: French 2027 first-round markets whose last price before the hour is within 20c of 0 or 1; otherwise the unchanged order rules
(100 shares a side, 1 tick behind the best, cash limit, no new stock above 50% of the bankroll, at most $250 of stock in the subject).
Accounts of $1,000 on every recorded big-pool hour since 2026-12-17 22:00 UTC, markets chosen from the hour before:
  zone  the rule         all  French markets at any price         mid  French markets further than 20c from 0 and 1
  ctrl  all pools of $100+ a day (rules of paper_pilot1_fix_500)
Warning: the rule was found on these same hours (all-pools account), so a good result here is NOT proof.

  python french_backtest.py replay | summary"""
import json, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import requests

import paper_edge as pe
from rn1bot.bookfills import REPO, load_meta

ROOT = Path(__file__).resolve().parent
OUT, WORK = ROOT / "french_test", Path(os.getenv("FRENCH_WORK") or ROOT / "data" / "french_work")
FRENCH, ZONE, LAST, BANK = re.compile("first round of the 2027 french", re.I), 0.20, "2026122315", 1000
ACCOUNTS = ("zone", "all", "mid", "ctrl")


def recordings() -> list:
    """(hour, run id, name, url) of every big-pool recording, oldest first."""
    head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.getenv("GITHUB_TOKEN") else {}
    out = []
    for page in range(1, 6):
        r = requests.get(f"https://api.github.com/repos/{REPO}/releases", params={"per_page": 50, "page": page}, headers=head, timeout=60)
        r.raise_for_status()
        for a in (a for rel in r.json() for a in rel["assets"]):
            p = a["name"].removesuffix(".tar").split("_")
            if a["name"].endswith(".tar") and len(p) == 4 and p[0] == "rwd" and p[1] + p[2] <= LAST:
                out.append((p[1] + p[2], p[3], a["name"], a["browser_download_url"]))
        if len(r.json()) < 50:
            break
    return sorted(out)


def _account(name: str, only: dict, k: str) -> None:
    f = WORK / f"only_{name}.json"
    f.write_text(json.dumps({k: only.get(name, [])}))
    env = {**os.environ, "RN1_ROOT": str(ROOT), "PYTHONHASHSEED": "0", "PAPER_REC_DIR": str(WORK / "rec"), "PAPER_DIR": str(OUT / name),
           "PAPER_VARIANT": "ev_cap300_cl400_safe", "PAPER_BANKROLL": str(BANK), "PAPER_CASH_LIMIT": "1", "PAPER_EXIT_UNREC_H": "2",
           "PAPER_RANK_FROM": str(ROOT / "paper"), "PAPER_SET": f"guard_usd={BANK // 2};stop_add=true;exit_ticks=1"}
    if name == "ctrl":
        env["PAPER_MIN_RATE"] = "100"
    else:      # one subject: the $40 subject ban would end the account
        env |= {"PAPER_MIN_RATE": "0", "PAPER_SAFE_CLUSTER_LOSS": "-1000000", "PAPER_ONLY_FILE": str(f)}
    p = subprocess.run([sys.executable, "-c", "from rn1bot.paper_rewards import run; run()"], cwd=ROOT, env=env, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{name} {k}: {p.stderr[-2000:]}")
    (OUT / name / "ranking_hist.json").unlink(missing_ok=True)


def replay() -> None:
    ranked = set(json.loads((ROOT / "paper" / "ranking_hist.json").read_text()))
    for key, run_id, name, url in recordings():
        k, t0 = f"{key[:8]}/{key[8:]}", time.time()
        if f"{run_id}:{k}" not in ranked:
            print(f"{key} {run_id}: not ranked by the all-pools account, left out", flush=True)
            continue
        shutil.rmtree(WORK, ignore_errors=True)
        (WORK / "src").mkdir(parents=True)
        (WORK / "rec" / run_id).mkdir(parents=True)
        shutil.move(pe.get((name, url), WORK), WORK / "rec" / run_id / "recorder")
        _, meta = load_meta(WORK / "rec" / run_id / "recorder", only=k)
        toks = [t for t, m in meta.items() if FRENCH.search(str(m.get("question"))) and t == m["tokens"][0]]
        dist = pe.near_edge(toks, int(pe.start_of(key).timestamp())) if toks else {}
        only = {"zone": [t for t, d in dist.items() if d <= ZONE], "mid": [t for t, d in dist.items() if d > ZONE], "all": list(dist)}
        with ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda a: _account(a, only, k), ACCOUNTS))
        print(f"{key}: French {len(toks)}, priced {len(dist)}, in zone {len(only['zone'])}, {time.time() - t0:.0f} s", flush=True)
    shutil.rmtree(WORK, ignore_errors=True)


def summary() -> None:
    import pandas as pd
    d = {a: OUT / a / f"bankroll_{BANK / 1000:g}k" for a in ACCOUNTS}
    led = {a: pd.read_csv(p / "ledger.csv", dtype={"hour": str}) for a, p in d.items()}
    for a, x in led.items():        # stock value if sold, in place of its mid value
        gap = (x.inventory_liq - x.inventory_usd).fillna(0)
        x["sold"], x["pes"] = x.net + gap.diff().fillna(gap), x.net_pes + gap.diff().fillna(gap)
    allh = sorted(set().union(*(set(x.hour) for x in led.values())))
    third = [allh[len(allh) * i // 3] for i in range(3)] + ["9"]
    rng = np.random.default_rng(1)

    def err(x):
        b = x.groupby(x.hour.map(allh.index) // 6).pes.sum().to_numpy()
        return float(np.std(rng.choice(b, (4000, len(b))).sum(1)))
    days = sum(x for x in led["ctrl"].hours_covered) / 24
    o = [f"# French rule backtest, ${BANK:,} each", "", f"{len(allh)} hours, {allh[0]} to {allh[-1]} UTC. No real orders. Rules: french_backtest.py. "
         "The rule was found on these same hours: a good result is not proof.", "",
         "| Account | Hours | Markets an hour | Fills | Reward $ | Pessimistic reward $ | Fill result $ | Net if sold $ | Pessimistic $ (error) | Pessimistic by third | Pessimistic, % a day | Worst drop $ | Worst market $ | Stock at end $ |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a, x in led.items():
        c = x.pes.cumsum()
        m = pd.read_csv(d[a] / "markets.csv").groupby("question").net.sum()
        parts = " / ".join(f"{x.pes[(x.hour >= third[i]) & (x.hour < third[i + 1])].sum():.0f}" for i in range(3))
        o.append(f"| {a} | {len(x)} | {x.markets.mean():.0f} | {x.fills.sum()} | {x.reward.sum():.2f} | {x.reward_pes.sum():.2f} | {x.fill_pnl.sum():.2f} | {x.sold.sum():.2f} | "
                 f"{x.pes.sum():.2f} ({err(x):.0f}) | {parts} | {x.pes.sum() / BANK / days * 100:.2f}% | {(c.cummax().clip(lower=0) - c).max():.2f} | {m.min():.2f} | {x.inventory_usd.iloc[-1]:.0f} |")
    (OUT / "SUMMARY.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("\n".join(o))


if __name__ == "__main__":
    {"replay": replay, "summary": summary}[sys.argv[1]]()
