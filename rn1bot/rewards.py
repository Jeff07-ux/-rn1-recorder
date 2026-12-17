"""Stage 1 of the reward-farming test: how much liquidity reward a small two-sided quote would earn.

Method (Polymarket liquidity rewards, docs.polymarket.com/market-makers/liquidity-rewards):
  - Order score S = ((v - s) / v)^2 x size, where v = the market's max spread (cents) and s = the
    order's distance from the size-cutoff-adjusted midpoint (cents). Orders at s >= v and orders
    smaller than the market's min size do not count.
  - Qone = bids on the first token (= asks on the second), Qtwo = asks on the first token (= bids on
    the second). The recorded YES and NO books mirror each other, so the first token's book holds
    every order once.
  - Qmin = max(min(Qone, Qtwo), max(Qone, Qtwo) / c) with c = 3 when the midpoint is in 0.10-0.90,
    and min(Qone, Qtwo) outside it (two-sided required).
  - The book is sampled once a minute; a maker's daily share is the average of
    Qmin(maker) / sum of all makers' Qmin; the pool is rate_per_day (CLOB /rewards/markets/multi).

What this module does: for every recorded market with a reward pool, replay the first token's book,
sample it once a minute, and add a hypothetical maker quoting `size` shares on both sides
(at the best bid and the best ask, or `ticks_back` ticks behind them). It reports the reward that
maker would have earned, scaled to a day, and the capital its two bids tie up.

Approximations (stated in the report):
  - Recorded levels are aggregates of many orders. A level counts when its total size reaches the
    min size, which also counts small orders that do not qualify (the competition is overstated a
    little, so our share is conservative).
  - Adjusted midpoint = midpoint of the best bid and best ask that each hold at least the min size.
  - The sum of every maker's Qmin cannot be computed from aggregate levels. The central estimate
    applies the Qmin rule to the aggregate book; the optimistic and pessimistic bounds use
    max(Qone, Qtwo)/c and Qone + Qtwo.
  - The in-game multiplier b applies to everyone in the same sample and cancels in the share.
  - Fills, adverse selection and inventory are NOT included here (stage 2).

Usage: python -m rn1bot rewards [--dir data/recorder_gh/<run>/recorder] [--size 100] [--ticks-back 0]
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from .bookfills import load
from .paths import REPORTS, STATE

CLOB = "https://clob.polymarket.com"
C = 3.0
RATES = STATE / "reward_rates.json"


def fetch_rates(max_age_s: float = 6 * 3600) -> dict:
    """condition_id -> {rate_per_day, min_size, max_spread} for every market with a reward pool."""
    if RATES.exists() and time.time() - RATES.stat().st_mtime < max_age_s:
        return json.loads(RATES.read_text())
    import requests
    out, cur, pages = {}, None, 0
    while pages < 400:
        p = {"page_size": 500, "order_by": "rate_per_day", "position": "DESC"}
        if cur:
            p["next_cursor"] = cur
        r = requests.get(CLOB + "/rewards/markets/multi", params=p, timeout=30)
        r.raise_for_status()
        body = r.json()
        rows = body.get("data") or body.get("markets") or []
        for m in rows:
            now = time.strftime("%Y-%m-%d")
            rate = sum(float(c.get("rate_per_day") or 0) for c in (m.get("rewards_config") or [])
                       if (c.get("start_date") or "0") <= now <= (c.get("end_date") or "9999") or not c.get("end_date"))
            out[(m.get("condition_id") or "").lower()] = {
                "rate_per_day": rate, "min_size": float(m.get("rewards_min_size") or 0),
                "max_spread": float(m.get("rewards_max_spread") or 0), "question": m.get("question")}
        cur = body.get("next_cursor")
        pages += 1
        if not rows or not cur or cur in ("LTE=", "-1"):
            break
    RATES.write_text(json.dumps(out))
    print(f"rewards: {len(out):,} markets listed, {sum(1 for v in out.values() if v['rate_per_day'] > 0):,} with a pool")
    return out


def _sample(levels_b: dict, levels_a: dict, v_c: float, min_size: float, size: float, ticks_back: int, tick: float):
    """Score one minute. Returns (our Qmin, others' Qmin central, optimistic, pessimistic, our capital) or None."""
    bq = [p for p, s in levels_b.items() if s >= min_size]
    aq = [p for p, s in levels_a.items() if s >= min_size]
    if not bq or not aq:
        return None
    bb, ba = max(bq), min(aq)
    if bb >= ba:
        return None
    mid = (bb + ba) / 2

    def score(dist_c):
        return ((v_c - dist_c) / v_c) ** 2 if dist_c < v_c else 0.0

    q1 = sum(score((mid - p) * 100) * s for p, s in levels_b.items() if s >= min_size)
    q2 = sum(score((p - mid) * 100) * s for p, s in levels_a.items() if s >= min_size)
    inside = 0.10 <= mid <= 0.90

    def qmin(a, b):
        return max(min(a, b), max(a, b) / C) if inside else min(a, b)

    our_b = max(bb - ticks_back * tick, tick)
    our_a = min(ba + ticks_back * tick, 1 - tick)
    s1 = score((mid - our_b) * 100) * size
    s2 = score((our_a - mid) * 100) * size
    us = qmin(s1, s2)
    cap = size * our_b + size * (1 - our_a)           # cost of the two resting bids (YES bid + NO bid)
    return us, qmin(q1, q2), max(q1, q2) / C, q1 + q2, cap


def yield_for_market(ev: pd.DataFrame, cfg: dict, size: float, ticks_back: int, tick: float) -> dict | None:
    ts = ev["ts_ms"].to_numpy()
    kind, side = ev["kind"].to_numpy(), ev["side"].to_numpy()
    price = np.round(ev["price"].to_numpy().astype(float), 4)
    sz, rt = ev["size"].to_numpy(), ev["rt"].to_numpy()
    t0 = (int(ts.min()) // 60000 + 1) * 60000 + 30000          # sample at hh:mm:30
    samples = list(range(t0, int(ts.max()), 60000))
    if not samples:
        return None
    bids, asks, snap, qi, res = {}, {}, None, 0, []
    v_c, mn = cfg["max_spread"], cfg["min_size"]
    for i in range(len(ts)):
        while qi < len(samples) and samples[qi] <= ts[i]:
            r = _sample(bids, asks, v_c, mn, size, ticks_back, tick)
            res.append(r)
            qi += 1
        if kind[i] == 1:
            key = (ts[i], rt[i])
            if key != snap:
                bids.clear()
                asks.clear()
                snap = key
            (bids if side[i] == 0 else asks)[price[i]] = sz[i]
        elif kind[i] == 0:
            snap = None
            d = bids if side[i] == 0 else asks
            if sz[i] > 0:
                d[price[i]] = sz[i]
            else:
                d.pop(price[i], None)
        else:
            snap = None
    ok = [r for r in res if r is not None]
    if not ok:
        return None
    a = np.array(ok)
    us, cen, opt, pes, cap = a.T
    per_min = cfg["rate_per_day"] / 1440
    share = lambda d: us / np.where(us + d > 0, us + d, np.nan)  # noqa: E731
    return {"minutes": len(res), "scored_minutes": len(ok),
            "share_central": float(np.nanmean(share(cen))), "share_optimistic": float(np.nanmean(share(opt))),
            "share_pessimistic": float(np.nanmean(share(pes))),
            "reward_usd": float(np.nansum(share(cen)) * per_min),
            "reward_usd_opt": float(np.nansum(share(opt)) * per_min),
            "reward_usd_pes": float(np.nansum(share(pes)) * per_min),
            "capital_usd": float(np.mean(cap)), "others_qmin_median": float(np.median(cen)),
            "our_qmin_median": float(np.median(us))}


def analyze(root: Path | str, size: float = 100.0, ticks_back: int = 0, out: Path | str | None = None) -> pd.DataFrame:
    root = Path(root)
    rates = fetch_rates()
    rec = load(root)
    book, meta = rec["book"], rec["meta"]
    rows = []
    firsts = {}
    for tid, m in meta.items():
        if m.get("tokens") and tid == m["tokens"][0]:
            firsts[tid] = m
    have = set(book["token_id"].dropna().unique()) & set(firsts)
    sub = book[book["token_id"].isin(have)]
    for tid, ev in sub.groupby("token_id", sort=False):
        m = firsts[tid]
        cfg = rates.get((m.get("condition_id") or "").lower())
        if not cfg or cfg["rate_per_day"] <= 0 or cfg["max_spread"] <= 0:
            rows.append({"condition_id": m.get("condition_id"), "question": m.get("question"),
                         "type": m.get("sports_market_type"), "series": m.get("series"), "rate_per_day": 0.0})
            continue
        r = yield_for_market(ev.sort_values("ts_ms", kind="stable"), cfg, size, ticks_back, float(m.get("tick") or 0.01))
        if r is None:
            continue
        hours = r["minutes"] / 60
        r.update({"condition_id": m.get("condition_id"), "question": m.get("question"), "type": m.get("sports_market_type"),
                  "series": m.get("series"), "rate_per_day": cfg["rate_per_day"], "min_size": cfg["min_size"],
                  "max_spread_c": cfg["max_spread"], "game_start": m.get("game_start"), "hours": hours,
                  "reward_per_day": r["reward_usd"] / hours * 24 if hours else np.nan,
                  "reward_per_day_opt": r["reward_usd_opt"] / hours * 24 if hours else np.nan,
                  "reward_per_day_pes": r["reward_usd_pes"] / hours * 24 if hours else np.nan})
        r["yield_pct_per_day"] = r["reward_per_day"] / r["capital_usd"] * 100 if r["capital_usd"] else np.nan
        rows.append(r)
    df = pd.DataFrame(rows)
    out = Path(out) if out else REPORTS / f"REWARDS_{root.parent.name}.md"
    out.write_text(report(df, root, size, ticks_back), encoding="utf-8")
    df.to_parquet(out.with_suffix(".parquet"), index=False)
    print(f"rewards: {len(df)} markets; report {out}")
    return df


def report(df: pd.DataFrame, root: Path, size: float, ticks_back: int) -> str:
    pooled = df[df.rate_per_day > 0].copy() if "rate_per_day" in df else df.iloc[0:0]
    L = ["# Reward-farming stage 1: liquidity-reward yield of a small two-sided quote", "",
         f"- **Recording:** `{root}`",
         f"- **Hypothetical quote:** {size:g} shares on each side, {'at the best bid and ask' if not ticks_back else f'{ticks_back} tick(s) behind the best bid and ask'}, every minute the market is recorded.",
         f"- **Markets recorded:** {len(df)}. With a reward pool: {len(pooled)} (pools total ${pooled.rate_per_day.sum():,.0f}/day).",
         "- **Excludes:** fills, adverse selection and inventory risk (stage 2). Method and approximations: `rn1bot/rewards.py` docstring.",
         ""]
    if pooled.empty or "reward_per_day" not in pooled:
        L.append("No recorded market had a reward pool.")
        return "\n".join(L)
    pooled = pooled.dropna(subset=["reward_per_day"])
    tot_r, tot_c = pooled.reward_per_day.sum(), pooled.capital_usd.sum()
    L += ["## Headline", "",
          f"- **If quoted in every pooled market at once:** ${tot_r:,.2f}/day (optimistic ${pooled.reward_per_day_opt.sum():,.2f}, "
          f"pessimistic ${pooled.reward_per_day_pes.sum():,.2f}) on ${tot_c:,.0f} of resting bids: "
          f"**{tot_r / tot_c * 100:.3f}% of capital per day**.",
          f"- **Median share of a pool:** {pooled.share_central.median() * 100:.2f}% "
          f"(optimistic {pooled.share_optimistic.median() * 100:.2f}%, pessimistic {pooled.share_pessimistic.median() * 100:.2f}%).",
          f"- **Median pool:** ${pooled.rate_per_day.median():,.0f}/day; median market reward for us ${pooled.reward_per_day.median():,.3f}/day.",
          "- **Payout floor:** Polymarket does not pay amounts under $1 per day.", "",
          "## Best 15 markets by reward per $ of capital", "",
          "| Market | Type | Pool $/day | Our share | Our $/day (opt / pes) | Capital $ | Yield %/day | Hours |",
          "|---|---|---|---|---|---|---|---|"]
    for r in pooled.sort_values("yield_pct_per_day", ascending=False).head(15).itertuples():
        L.append(f"| {str(r.question)[:60]} | {r.type} | {r.rate_per_day:,.0f} | {r.share_central * 100:.2f}% | "
                 f"{r.reward_per_day:,.2f} ({r.reward_per_day_opt:,.2f} / {r.reward_per_day_pes:,.2f}) | {r.capital_usd:,.0f} | "
                 f"{r.yield_pct_per_day:.3f} | {r.hours:.1f} |")
    L += ["", "## By market type", "", "| Type | Markets | Pools $/day | Our $/day | Capital $ | Yield %/day | Median share |",
          "|---|---|---|---|---|---|---|"]
    for t, g in pooled.groupby(pooled.type.fillna("?")):
        L.append(f"| {t} | {len(g)} | {g.rate_per_day.sum():,.0f} | {g.reward_per_day.sum():,.2f} | {g.capital_usd.sum():,.0f} | "
                 f"{g.reward_per_day.sum() / g.capital_usd.sum() * 100:.3f} | {g.share_central.median() * 100:.2f}% |")
    return "\n".join(L)
