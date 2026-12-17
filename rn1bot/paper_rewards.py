"""Paper-trading rewards bot: a forward test on hours nobody has tuned on.

Each finished hour of the rewards recorder (GitHub release `rwd-YYYYMMDD`) is replayed once, in order,
with the chosen strategy (PAPER_PARAMS). Our orders are virtual: they use the calibrated queue/fill model
of `mmsim.py` and are scored for liquidity rewards every minute with the official formula.
Inventory carries from hour to hour (and is booked at the last mid), so the ledger is one continuous
account. No order is ever sent: this module has no trading code.

Two accounts:
  - all markets (PAPER_DIR): quotes every pooled market, about $45k of resting bids.
  - bankroll (PAPER_DIR/bankroll_<N>k): a fixed bankroll (BANKROLL, default $5,000). Each hour it quotes
    only the markets with the best reward per $ in the PREVIOUS hour (known at the time, no lookahead),
    as many as fit in the bankroll minus the value of the inventory it already holds.

Files (per account):
  state.json   hours already processed + open inventory per token (yes, no, last mid)
  ledger.csv   one row per hour: reward, fill PnL (mark-to-market), fills, inventory
  markets.csv  per-hour, per-market detail
  SCORECARD.md running totals and the last 24 hours

Run: python -m rn1bot paper-rewards [--fetch]
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

import numpy as np
import pandas as pd

from .bookfills import GH_DIR, fetch, load
from .mmsim import Params, simulate
from .paths import STATE

PAPER_DIR = Path(os.getenv("PAPER_DIR", STATE / "paper"))
REC_DIR = Path(os.getenv("PAPER_REC_DIR", GH_DIR / "rewards"))

# The strategy under test, frozen before the forward test started (2026-12-17): 100 shares (or the
# market's min size) on both sides, one tick behind the best, quotes pulled for 60 s after a 2c mid jump.
PAPER_PARAMS = Params("paper_rw_1back_jump", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                      rewards=True, rebate_bps=0, inv_cap=300)


def _hours(rec_dir: Path) -> list[tuple[str, Path, str]]:
    """(sort key, run dir, 'YYYYMMDD/HH') for every recorded hour, oldest first."""
    out = []
    for run in sorted(p for p in rec_dir.glob("*") if p.is_dir()):
        root = run / "recorder"
        keys = {f"{f.parent.name}/{f.name[:2]}" for f in root.glob("*/*_book_*.parquet")
                if re.match(r"\d{8}$", f.parent.name)}
        out += [(k.replace("/", "") + run.name, root, k) for k in keys]
    return sorted(out)


BANKROLL = float(os.getenv("PAPER_BANKROLL", "5000"))
BANK_DIR = PAPER_DIR / f"bankroll_{BANKROLL / 1000:g}k"


def _load_state(d: Path = PAPER_DIR) -> dict:
    f = d / "state.json"
    return json.loads(f.read_text()) if f.exists() else {"done": [], "pos": {}, "started": None}


def _inv_usd(state: dict) -> float:
    return float(sum(y * m + n * (1 - m) for y, n, m in state["pos"].values() if m == m))


def step(rec: dict, root: Path, key: str, state: dict, d: Path = PAPER_DIR, tokens: set | None = None):
    """Replay one hour for one account, update its inventory in state; returns (ledger row, per-market result)."""
    init = {t: tuple(v) for t, v in state["pos"].items()}
    res, fl = simulate(rec, PAPER_PARAMS, init=init, tokens=None if tokens is None else set(tokens) | set(init))
    res = res[(res.rate_per_day > 0) | res.token.isin(set(init))]
    if res.empty:
        return None, res
    for r in res.itertuples():
        if r.left_yes > 1e-9 or r.left_no > 1e-9:
            state["pos"][r.token] = [r.left_yes, r.left_no, r.final_mid]
        else:
            state["pos"].pop(r.token, None)
    hours = (rec["book"]["rt"].max() - rec["book"]["rt"].min()) / 3600
    inv_usd = _inv_usd(state)
    det = res.assign(hour=key, net=res.reward + res.pnl_mark)[
        ["hour", "token", "question", "rate_per_day", "reward", "pnl_mark", "net", "notional", "left_yes", "left_no"]]
    det = det[(det.reward > 0) | (det.notional > 0) | (det.left_yes + det.left_no > 0)]
    f = d / "markets.csv"
    det.to_csv(f, mode="a", header=not f.exists(), index=False)
    row = {"hour": key, "run": root.parent.name, "hours_covered": round(hours, 3), "markets": int((res.rate_per_day > 0).sum()),
            "fills": len(fl), "notional": round(float(res.notional.sum()), 2),
            "reward": round(float(res.reward.sum()), 4), "reward_pes": round(float(res.reward_pes.sum()), 4),
            "reward_opt": round(float(res.reward_opt.sum()), 4), "fill_pnl": round(float(res.pnl_mark.sum()), 4),
            "net": round(float(res.reward.sum() + res.pnl_mark.sum()), 4),
            "net_pes": round(float(res.reward_pes.sum() + res.pnl_mark.sum()), 4),
            "mo60_c": round(float((fl.mo_60_c * fl["size"]).sum() / fl["size"].sum()), 3) if len(fl) else np.nan,
            "inventory_usd": round(inv_usd, 2), "open_positions": len(state["pos"]),
            "capital_bids": round(float(res.loc[res.rate_per_day > 0, "capital"].sum()), 0)}
    return row, res


def scorecard(d: Path = PAPER_DIR) -> Path:
    led = pd.read_csv(d / "ledger.csv")
    st = _load_state(d)
    bank = d != PAPER_DIR
    tot_h = led.hours_covered.sum()
    last = led.tail(24)

    def block(d: pd.DataFrame) -> list[str]:
        h = d.hours_covered.sum()
        per_day = 24 / h if h else float("nan")
        return [f"- **Hours replayed:** {len(d)} ({h:.1f} h of data).",
                f"- **Reward:** ${d.reward.sum():,.2f} (pessimistic ${d.reward_pes.sum():,.2f}, optimistic ${d.reward_opt.sum():,.2f}).",
                f"- **Fill PnL** (marked to mid): ${d.fill_pnl.sum():,.2f} on {int(d.fills.sum()):,} fills, ${d.notional.sum():,.0f} traded.",
                f"- **Net:** ${d.net.sum():,.2f}, pessimistic ${d.net_pes.sum():,.2f}. That is about ${d.net.sum() * per_day:,.0f} per day "
                f"(pessimistic ${d.net_pes.sum() * per_day:,.0f}).",
                f"- **Hours with a positive net:** {(d.net > 0).sum()} of {len(d)}."]

    L = [f"# Paper trading: rewards bot, {'bankroll $' + format(BANKROLL, ',.0f') if bank else 'all pooled markets'} (forward test)", "",
         f"Strategy (frozen): `{PAPER_PARAMS.name}`. Size {PAPER_PARAMS.size:g} shares a side, {PAPER_PARAMS.ticks_back} tick behind the best, "
         f"quotes pulled {PAPER_PARAMS.pull_ms // 1000} s after a {PAPER_PARAMS.jump_c:g}c mid jump, inventory cap {PAPER_PARAMS.inv_cap:g} shares.",
         f"No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started {st.get('started')}.", "",
         "## Since start", *block(led), "",
         f"- **Open inventory now:** ${led.inventory_usd.iloc[-1]:,.2f} across {int(led.open_positions.iloc[-1])} tokens. Its marks are included in the fill PnL.",
         (f"- **Bankroll:** ${BANKROLL:,.0f}, fixed (profits not reinvested). Net since start = {led.net.sum() / BANKROLL * 100:+.2f}% "
          f"(pessimistic {led.net_pes.sum() / BANKROLL * 100:+.2f}%). Markets are chosen each hour by the previous hour's reward per $; "
          f"last hour quoted {int(led.markets.iloc[-1])} markets with about ${led.capital_bids.iloc[-1]:,.0f} of bids."
          if bank else f"- **Resting bids:** about ${led.capital_bids.iloc[-1]:,.0f} (100 shares on both sides of every pooled market)."), "",
         "## Last 24 hours replayed", *block(last), "",
         "## By hour", "",
         "| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in led.tail(48).itertuples():
        L.append(f"| {r.hour} | {r.markets} | {r.fills} | {r.reward:,.2f} | {r.fill_pnl:,.2f} | {r.net:,.2f} | {r.net_pes:,.2f} | "
                 f"{r.mo60_c:+.2f} | {r.inventory_usd:,.0f} |")
    m = pd.read_csv(d / "markets.csv")
    g = m.groupby("question").agg(net=("net", "sum"), reward=("reward", "sum"), fills=("pnl_mark", "sum")).sort_values("net")
    L += ["", "## Worst and best markets since start", "", "| Market | Reward $ | Fill PnL $ | Net $ |", "|---|---|---|---|"]
    for q, r in pd.concat([g.head(8), g.tail(8)]).iterrows():
        L.append(f"| {str(q)[:80]} | {r.reward:,.2f} | {r.fills:,.2f} | {r.net:,.2f} |")
    out = d / "SCORECARD.md"
    out.write_text("\n".join(L), encoding="utf-8")
    return out


def _ranking(res: pd.DataFrame) -> dict:
    """Reward per $ of resting bids by market in this hour, for choosing the next hour's markets."""
    r = res[(res.rate_per_day > 0) & (res.capital > 0)]
    return {t: {"y": float(rw / cap), "capital": float(cap)} for t, rw, cap in zip(r.token, r.reward, r.capital)}


def _pick(rank: dict, budget: float) -> set:
    out, used = set(), 0.0
    for t, v in sorted(rank.items(), key=lambda kv: -kv[1]["y"]):
        if v["y"] <= 0 or used + v["capital"] > budget:
            continue
        out.add(t)
        used += v["capital"]
    return out


def _book(d: Path, state: dict, row: dict | None, key: str, label: str) -> None:
    state["started"] = state["started"] or key
    if row:
        f = d / "ledger.csv"
        pd.DataFrame([row]).to_csv(f, mode="a", header=not f.exists(), index=False)
        print(f"paper[{label}] {key}: reward ${row['reward']:.2f}, fill PnL ${row['fill_pnl']:.2f}, net ${row['net']:.2f}", flush=True)
    (d / "state.json").write_text(json.dumps(state))


def run(do_fetch: bool = False, start_after: str | None = None) -> None:
    """Process every finished hour not yet in the ledger. start_after = 'YYYYMMDDHH' skips older hours
    (they still produce the market ranking used by the bankroll account's first hour)."""
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    BANK_DIR.mkdir(parents=True, exist_ok=True)
    state, bstate = _load_state(), _load_state(BANK_DIR)
    rank_f = PAPER_DIR / "ranking.json"
    rank = json.loads(rank_f.read_text()) if rank_f.exists() else {}
    if do_fetch:
        # never download an hour again once it is in the ledger (a fresh CI runner has no download list)
        REC_DIR.mkdir(parents=True, exist_ok=True)
        seen_f = REC_DIR / "downloaded.txt"
        seen = set(seen_f.read_text().split()) if seen_f.exists() else set()
        for tag in state["done"]:
            run_id, key = tag.split(":")
            seen.add(f"rwd_{key.replace('/', '_')}_{run_id}.tar")
        seen_f.write_text("\n".join(sorted(seen)))
        fetch(dest=REC_DIR, prefix="rwd")
    done = set(state["done"])
    new = 0
    for sk, root, key in _hours(REC_DIR):
        tag = f"{root.parent.name}:{key}"
        if tag in done:
            continue
        rec = load(root, only=key)
        if start_after and sk[:10] <= start_after:     # used to choose the strategy: not part of the forward test
            res, _ = simulate(rec, PAPER_PARAMS)
            rank = _ranking(res)
            state["done"].append(tag)
            bstate["done"].append(tag)
        else:
            row, res = step(rec, root, key, state)
            state["done"].append(tag)
            _book(PAPER_DIR, state, row, key, "all")
            if rank:                                      # bankroll account: markets chosen from the previous hour only
                pick = _pick(rank, BANKROLL - _inv_usd(bstate))
                brow, _ = step(rec, root, key, bstate, BANK_DIR, tokens=pick)
                bstate["done"].append(tag)
                _book(BANK_DIR, bstate, brow, key, f"bankroll {BANKROLL:,.0f}")
            if res is not None and len(res):
                rank = _ranking(res)
        rank_f.write_text(json.dumps(rank))
        (PAPER_DIR / "state.json").write_text(json.dumps(state))
        (BANK_DIR / "state.json").write_text(json.dumps(bstate))
        new += 1
    for d in (PAPER_DIR, BANK_DIR):
        if (d / "ledger.csv").exists():
            print(f"scorecard {scorecard(d)}")
    if not new:
        print("paper: no new hours")
