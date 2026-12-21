"""Dry-run live engine for the rewards maker (phase 1): live books in, the orders it would place out.

It sends nothing. This module has no order signing, no key handling and no order endpoint: it reads the public
market channel and public REST data, runs the paper strategy on the live feed, and writes every order it WOULD
place or cancel to an intents log. SENDS_ORDERS is False and no code path sends an order. A real executor
(phase 2) needs its own module behind the LIVE gates of execution.LiveExecutor, with a key the user sets.

How it works
  Feed     one Polymarket market-channel websocket (public) for both tokens of every quoted market. Messages
           become the events the recorder stores (kind 0 = level delta, 1 = snapshot level, 2 = trade print on
           the first token's price scale), with the recorder's 0.10 window filter, so the engine sees what the
           paper replay sees.
  Engine   mmsim.MakerEngine, the paper simulator's core, one per account. Events are processed in server-time
           order DELAY_MS behind the feed, because the queue model matches a level decrease to trade prints up
           to 1.5 s later. Its fills are a shadow estimate from the queue model, not real fills.
  Pick     at each UTC hour, as the paper bankroll account does: the newest paper ranking (GitHub
           paper/ranking.json: reward per $ of resting bids in the previous replayed hour) through
           paper_rewards._pick with the profile's rules, the "_safe" skip list from this account's own
           markets.csv, and held markets that the filter blocks quoting only the side that pairs them off.
  Intents  place / cancel / fill (shadow) / merge, written as the real order: a bid is a BUY of the first token
           at p; an ask is a BUY of the second token at 1 - p. Every placement is checked against the token's
           tick, the price range and the exchange minimum order size.
  Checks   every minute: the engine's best bid and ask against the server's, open-order $ against the shadow
           USDC balance, order actions per minute, feed lag, late events and reconnects.

Files per account, in data/state/live_dry/<profile>/: state.json, ledger.csv and markets.csv (the paper account's
columns, one row per hour), intents/<YYYYMMDD>/<HH>.jsonl, health.jsonl and STATUS.md.
A file named STOP in data/state/live_dry stops the engine cleanly: cancel-all intents, then the hour is booked.

Differences from the paper replay (by design):
  - the book is continuous across hours (paper starts each hour from that hour's recorded files), and orders
    stay in place across the hour boundary (paper starts each hour with no orders);
  - the ranking is the newest one on GitHub, usually one hour older than the one paper uses for that hour;
  - mark-outs are not computed (ledger column mo60_c is empty).

Run: python -m rn1bot live-maker [--profiles pilot1,pilot2] [--hours N]
"""
from __future__ import annotations

import asyncio
import heapq
import json
import math
import time
from collections import Counter
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

from .http import CLOB_API, Http
from .mmsim import MakerEngine, MarketState, Params
from .paths import STATE

try:
    import orjson
    _loads = orjson.loads
except ImportError:  # pragma: no cover
    _loads = json.loads

SENDS_ORDERS = False              # phase 1: dry run. Nothing in this module can send an order.

OUT = STATE / "live_dry"
WS_URL = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
RANK_BASE = "https://raw.githubusercontent.com/Jeff07-ux/-rn1-recorder/main/paper/"
DELAY_MS = 1600                   # events are processed this far behind the feed (trade window 1500 ms + margin)
WINDOW = 0.10                     # the recorder drops level deltas farther than this from the mid
PING_S = 10.0
SHARD_TOKENS = 50                 # tokens per websocket: 200 caused lag of up to 38 s on GitHub runners
META_REFRESH_S = 600.0
RANK_REFRESH_S = 300.0
PRINT_KEEP_MS = 10_000            # trade prints older than this are dropped from the match lists
DEFAULT_MIN_ORDER = 5.0           # shares, when the REST book gives no min_order_size

# The two pilot candidates, with the paper account each one mirrors on GitHub. Since 2026-12-20 both carry the
# inventory fix of data/state/allhours_1220 (approved by the user 2026-12-20): stop adding inventory at 50% of the
# bankroll (guard_usd + stop_add), quote the pairing side 1 tick closer while above it (exit_ticks), and sell a held
# position once its market has been out of the reward pools for exit_unrec_h hours in a row (paper:
# PAPER_EXIT_UNREC_H). pilot2 changed from jump5 + depth 3x + spread 2 to jump5 + the fix.
PROFILES = {
    "pilot1": {"label": "$500, pools paying at least $100 a day, inventory cap 50% + exit", "bankroll": 500.0,
               "variant": "ev_cap300_cl400_safe", "min_rate": 100.0,
               "params": {"guard_usd": 250.0, "stop_add": True, "exit_ticks": 1}, "exit_unrec_h": 2,
               "paper_twin": "paper_pilot1_fix_500"},
    "pilot2": {"label": "$1k, jump guard 5c, inventory cap 50% + exit", "bankroll": 1000.0,
               "variant": "ev_cap300_cl400_safe", "min_rate": 0.0,
               "params": {"jump_c": 5.0, "guard_usd": 500.0, "stop_add": True, "exit_ticks": 1}, "exit_unrec_h": 2,
               "paper_twin": "paper_jump5_fix_1k"},
}

LEDGER_COLS = ["hour", "run", "hours_covered", "markets", "fills", "notional", "reward", "reward_pes", "reward_opt",
               "fill_pnl", "net", "net_pes", "mo60_c", "inventory_usd", "inventory_liq", "open_positions",
               "capital_bids"]


def profile_params(prof: dict) -> Params:
    """The paper account's parameters for a profile: the variant, its caps scaled to the bankroll (CAP_SHARE),
    then the profile's overrides (the PAPER_* environment overrides of the GitHub account)."""
    from .paper_rewards import CAP_SHARE, VARIANTS
    p = VARIANTS[prof["variant"]]
    bank = float(prof["bankroll"])
    p = replace(p, event_cap_usd=min(p.event_cap_usd, CAP_SHARE * bank) if p.event_cap_usd else 0.0,
                cluster_cap_usd=min(p.cluster_cap_usd, CAP_SHARE * bank) if p.cluster_cap_usd else 0.0)
    return replace(p, **prof.get("params", {}))


def hour_key(t_ms: float) -> str:
    return datetime.fromtimestamp(t_ms / 1000, timezone.utc).strftime("%Y%m%d/%H")


def _f(v) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return float("nan")


# ---------------------------------------------------------------- feed messages to engine events
def events_from_message(x: dict, rt: float, first_of: dict, window: float = WINDOW) -> list[tuple]:
    """One market-channel message as engine events (ts_ms, kind, first token, side, price, size, rt, server
    best bid, server best ask, check). first_of maps both tokens of every subscribed market to the first token.
    Same rules as recorder.BookWriter.add plus mmsim.simulate: only the first token's book is kept, prints of
    the second token are mapped to 1 - price, and deltas farther than `window` from the mid are dropped.
    check = True on the last change of the first token in a price_change message (compare the books there)."""
    et = x.get("event_type")
    try:
        ts = int(x.get("timestamp"))
    except (TypeError, ValueError):
        return []
    out = []
    if et == "price_change":
        last = None
        for pc in x.get("price_changes") or []:
            a = pc.get("asset_id")
            first = first_of.get(a)
            if first is None or first != a:
                continue
            bb, ba, p = _f(pc.get("best_bid")), _f(pc.get("best_ask")), _f(pc.get("price"))
            if window and bb == bb and ba == ba and abs(p - (bb + ba) / 2) > window:
                continue
            out.append([ts, 0, a, 0 if pc.get("side") == "BUY" else 1, round(p, 4), _f(pc.get("size")), rt,
                        round(bb, 4), round(ba, 4), False])
            last = len(out) - 1
        if last is not None:
            out[last][9] = True
        return [tuple(e) for e in out]
    if et == "book":
        a = x.get("asset_id")
        if first_of.get(a) != a:
            return []
        for side, key in ((0, "bids"), (1, "asks")):
            for lv in x.get(key) or []:
                out.append((ts, 1, a, side, round(_f(lv.get("price")), 4), _f(lv.get("size")), rt, math.nan, math.nan,
                            False))
        return out
    if et == "last_trade_price":
        a = x.get("asset_id")
        first = first_of.get(a)
        if first is None:
            return []
        p = _f(x.get("price"))
        return [(ts, 2, first, 0 if x.get("side") == "BUY" else 1, round(p if first == a else 1 - p, 4),
                 _f(x.get("size")), rt, math.nan, math.nan, False)]
    return []


# ---------------------------------------------------------------- one dry-run account
class Account:
    """One profile: its own engine, market pick, inventory and files. Driven by LiveMaker."""

    def __init__(self, name: str, prof: dict, d: Path, feed: "LiveMaker | None" = None):
        self.name, self.prof, self.d = name, prof, d
        self.feed = feed
        self.prm = profile_params(prof)
        self.bankroll = float(prof["bankroll"])
        self.min_rate = float(prof.get("min_rate") or 0)
        d.mkdir(parents=True, exist_ok=True)
        f = d / "state.json"
        self.state = json.loads(f.read_text()) if f.exists() else {}
        for k, v in (("done", []), ("pos", {}), ("liq", {}), ("started", None), ("usdc_flow", 0.0)):
            self.state.setdefault(k, v)
        self.eng = MakerEngine(self.prm, {}, on_intent=self._on_intent, cash=0.0)
        self.cash0: dict[str, float] = {}       # market -> cash right after the hour's rebase
        self.eng.cash_free = self.usdc()         # cash limit from the start; refreshed every minute
        self.hour: str | None = None
        self.t0 = 0
        self.rank_tag = None
        self.pick: set = set()
        self.open: dict[int, list] = {}          # oid -> [market, sim side, token, price, size]
        self.counts = Counter()                  # intents and checks this minute
        self.hour_counts = Counter()
        self.issues = Counter()
        self._intent_f = None
        self._intent_key = None
        self.exit_pnl, self.exit_n = 0.0, 0     # this hour's exits (exit_unrec_h)

    # ------------------------------------------------ intents
    def _write(self, rec: dict) -> None:
        key = hour_key(rec["t"])
        if key != self._intent_key:
            if self._intent_f:
                self._intent_f.close()
            p = self.d / "intents" / f"{key}.jsonl"
            p.parent.mkdir(parents=True, exist_ok=True)
            self._intent_f = open(p, "a", encoding="utf-8")
            self._intent_key = key
        self._intent_f.write(json.dumps(rec, separators=(",", ":")) + "\n")

    def order_spec(self, tid: str, side: str, price: float, size: float = 0.0) -> tuple[str | None, float, str]:
        """The real order of a quote: a bid buys the first token at p, an ask buys the second token at 1 - p.
        When the order only pairs off shares held (size <= the held NO for a bid, the held YES for an ask), it is sent
        as a sale of those shares instead (same price and result, no cash held): a bid sells NO at 1 - p, an ask
        sells YES at p."""
        toks = (self.eng.firsts.get(tid) or {}).get("tokens") or [tid, None]
        s = self.eng.st.get(tid)
        if side == "bid":
            if s is not None and size > 0 and s.no + 1e-9 >= size:
                return toks[1], round(1 - price, 4), "SELL"
            return toks[0], round(price, 4), "BUY"
        if s is not None and size > 0 and s.yes + 1e-9 >= size:
            return toks[0], round(price, 4), "SELL"
        return toks[1], round(1 - price, 4), "BUY"

    def check_order(self, tid: str, token: str | None, price: float, size: float) -> list[str]:
        feed = self.feed
        tick = (feed.tick.get(token) if feed else None) or 0.01
        mins = (feed.min_order.get(token) if feed else None) or DEFAULT_MIN_ORDER
        out = []
        if token is None:
            out.append("no_token")
        if abs(price / tick - round(price / tick)) > 1e-6:
            out.append("off_tick")
        if not (tick - 1e-9 <= price <= 1 - tick + 1e-9):
            out.append("price_range")
        if size + 1e-9 < mins:
            out.append("below_min_size")
        if abs(size * 100 - round(size * 100)) > 1e-6:
            out.append("size_decimals")
        return out

    def _on_intent(self, d: dict) -> None:
        tid, side, act = d["token"], d["side"], d["action"]
        m = self.eng.firsts.get(tid) or {}
        token, price, buy_sell = self.order_spec(tid, side, d["price"], float(d.get("size") or 0))
        rec = {"t": d["t"], "wall": round(time.time(), 3), "acct": self.name, "action": act, "oid": d["oid"],
               "market": m.get("condition_id"), "first": tid, "q": side, "p_first": d["price"], "question": str(m.get("question") or "")[:90],
               "order": {"token_id": token, "side": buy_sell, "price": price, "size": round(float(d["size"]), 6),
                         "post_only": True}}
        if act == "place":
            iss = self.check_order(tid, token, price, float(d["size"]))
            rec["ok"] = not iss
            if iss:
                rec["issues"] = iss
                self.issues.update(iss)
                self.counts["invalid"] += 1
                self.hour_counts["invalid"] += 1
            if float(d["size"]) + 1e-9 < float(m.get("rewards_min_size") or 0):
                rec["reward_eligible"] = False
            self.open[d["oid"]] = [tid, side, token, price, float(d["size"]), buy_sell]
        elif act == "cancel":
            if self.open.pop(d["oid"], None) is None:
                rec["note"] = "not_open"
        elif act == "fill":
            o = self.open.get(d["oid"])
            if o is None:
                rec["note"] = "fill_during_cancel"
            else:
                o[4] -= float(d["size"])
                if o[4] <= 1e-9:
                    self.open.pop(d["oid"], None)
            rec["shadow"] = True
        self.counts[act] += 1
        self.hour_counts[act] += 1
        self._write(rec)
        if act == "fill" and d.get("merged", 0) > 0:
            toks = m.get("tokens") or [None, None]
            self._write({"t": d["t"], "wall": rec["wall"], "acct": self.name, "action": "merge", "market": m.get("condition_id"),
                         "question": rec["question"], "shares": round(float(d["merged"]), 6), "tokens": toks, "shadow": True})
            self.counts["merge"] += 1
            self.hour_counts["merge"] += 1

    def cancel_all(self, t: int, why: str) -> None:
        for oid, (tid, side, token, price, size, buy_sell) in list(self.open.items()):
            self._write({"t": t, "wall": round(time.time(), 3), "acct": self.name, "action": "cancel", "oid": oid,
                         "first": tid, "q": side, "why": why, "order": {"token_id": token, "side": buy_sell, "price": price,
                                                           "size": round(size, 6)}})
            self.counts["cancel"] += 1
        self.open.clear()
        for s in self.eng.st.values():
            s.bid = s.ask = s.pend_bid = s.pend_ask = None

    # ------------------------------------------------ money
    def reserved_usd(self) -> float:
        return float(sum(p * z for _, _, _, p, z, bs in self.open.values() if bs == "BUY"))   # sales hold no cash

    def usdc(self) -> float:
        """Shadow USDC balance: the bankroll plus every cash flow so far (fills paid, merges received)."""
        flow = sum(s.cash - self.cash0.get(t, s.cash) for t, s in self.eng.st.items())
        return self.bankroll + float(self.state["usdc_flow"]) + flow

    def inv_usd(self) -> float:
        out = 0.0
        for s in self.eng.st.values():
            m = s.final_mid
            if m == m:
                out += s.yes * m + s.no * (1 - m)
        return out

    # ------------------------------------------------ hours
    def exit_unrecorded(self, t_ms: int, meta: dict) -> tuple[float, int]:
        """Profile rule exit_unrec_h (paper: PAPER_EXIT_UNREC_H): a held market that has been out of the reward pools
        for exit_unrec_h hour opens in a row is sold at its last liquidation value. Until then it pairs off only
        (reduce_only, below). Dry run: the sale is logged as an "exit" intent and booked; nothing is sent.
        Returns (PnL against the mark, positions closed) for the hour's ledger row."""
        exit_h = int(self.prof.get("exit_unrec_h") or 0)
        if not exit_h:
            return 0.0, 0
        unrec, liq = self.state.setdefault("unrec", {}), self.state.setdefault("liq", {})
        pnl, n = 0.0, 0
        for tid in list(self.state["pos"]):
            if tid in meta:
                unrec.pop(tid, None)
                continue
            unrec[tid] = unrec.get(tid, 0) + 1
            if unrec[tid] < exit_h:
                continue
            self._drop(tid, t_ms)                       # cancel its quotes and book its cash so far
            y, no, m = self.state["pos"].pop(tid)
            mark = y * m + no * (1 - m) if m == m else 0.0
            value = float(liq.pop(tid, mark))
            unrec.pop(tid)
            self.state["usdc_flow"] += value            # shadow USDC receives the sale
            pnl += value - mark
            n += 1
            self._write({"t": t_ms, "wall": round(time.time(), 3), "acct": self.name, "action": "exit", "first": tid,
                         "yes": round(float(y), 6), "no": round(float(no), 6), "mid": m, "value": round(value, 4),
                         "pnl_vs_mark": round(value - mark, 4), "hours_out_of_pools": exit_h})
        if n:
            print(f"[{self.name}] exit: sold {n} positions out of the pools for {exit_h} h, PnL against mark ${pnl:.2f}",
                  flush=True)
        return pnl, n

    def open_hour(self, key: str, t_ms: int, rank: dict, rank_tag, meta: dict) -> None:
        """Choose this hour's markets (paper_rewards bankroll rules) and set the engine up for them."""
        from .paper_rewards import _inv_usd, _pick, _safe_blocked, _safe_skip
        self.exit_pnl, self.exit_n = self.exit_unrecorded(t_ms, meta)
        safe = self.prm.name.endswith("_safe")
        skip = _safe_skip(self.d, meta) if safe else None
        held = set(self.state["pos"])
        pick = _pick(rank, self.bankroll - _inv_usd(self.state), meta, self.prm, held=held, skip=skip,
                     min_rate=self.min_rate) if rank else set()
        blocked = _safe_blocked(self.state, meta, skip) if skip is not None else set()
        want = pick | held
        for tid in list(self.eng.st):
            if tid not in want:
                self._drop(tid, t_ms)
        unknown = set()
        for tid in sorted(want):
            m = meta.get(tid)
            if tid in self.eng.st:
                if m is not None:
                    self.eng.update_meta(tid, m)
                else:                                   # pool gone from the rewards list: pair off only
                    unknown.add(tid)
                continue
            if m is None:
                unknown.add(tid)
                continue
            s = MarketState()
            y, n, m0 = self.state["pos"].get(tid, (0.0, 0.0, float("nan")))
            if m0 == m0:
                s.yes, s.no, s.final_mid = float(y), float(n), float(m0)
            self.eng.add_market(tid, m, s)
        self.eng.reduce_only = (blocked | unknown) & set(self.eng.st)
        self._rebase()
        self.hour, self.t0, self.rank_tag, self.pick = key, t_ms, rank_tag, pick
        self.state["started"] = self.state["started"] or key
        # the hour's starting point, so live_compare can replay the recorded hour from the same place
        snap = {"hour": key, "t0": t_ms, "rank_tag": rank_tag, "pick": sorted(pick), "markets": sorted(self.eng.st),
                "reduce_only": sorted(self.eng.reduce_only), "bankroll": self.bankroll, "params": self.prm.__dict__,
                "pairs": {t: self.eng.firsts[t].get("tokens") for t in self.eng.st},
                "init": {t: [s.yes, s.no, s.final_mid] for t, s in self.eng.st.items() if s.yes > 1e-9 or s.no > 1e-9},
                "open_orders": {t: [[o.price, o.left, o.oid] if o is not None and o.left > 0 else None
                                    for o in (MakerEngine.current(s, "bid"), MakerEngine.current(s, "ask"))]
                                for t, s in self.eng.st.items()}}
        f = self.d / "hours" / f"{key.replace('/', '_')}.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(snap, default=str))
        self.hour_counts = Counter()
        self.save()
        print(f"[{self.name}] {key}: {len(pick)} picked, {len(held)} held, {len(self.eng.reduce_only)} pair-off only, "
              f"ranking {rank_tag}", flush=True)

    def _drop(self, tid: str, t_ms: int) -> None:
        s = self.eng.st.get(tid)
        if s is None:
            return
        for side in ("bid", "ask"):
            self.eng.set_side(s, side, t_ms, None, tid)
            # the engine keeps a cancelling order until its cancel lands; the market is leaving now
        for oid, o in list(self.open.items()):
            if o[0] == tid:
                self.open.pop(oid, None)
        self.state["usdc_flow"] += s.cash - self.cash0.pop(tid, s.cash)
        self.eng.remove_market(tid)

    def _rebase(self) -> None:
        """Start the hour's accounting, as paper does: carried inventory booked at the last mid."""
        for tid, s in self.eng.st.items():
            if tid in self.cash0:
                self.state["usdc_flow"] += s.cash - self.cash0[tid]
            m = s.final_mid
            s.cash = -(s.yes * m + s.no * (1 - m)) if m == m else 0.0
            self.cash0[tid] = s.cash
            s.notional = s.pairs = s.rw = s.rw_opt = s.rw_pes = 0.0
            s.minutes = s.minutes_scored = 0
        self.eng.fills_log.clear()

    def close_hour(self, t_ms: int) -> dict | None:
        """Book the hour: one ledger row and per-market rows with the paper account's columns."""
        if self.hour is None:
            return None
        init = set(self.state["pos"])
        res = self.eng.results()
        fills = len(self.eng.fills_log)
        f = self.d / "hours" / f"{self.hour.replace('/', '_')}_end.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps({"hour": self.hour, "t1": t_ms, "results": res.to_dict("records"),
                                 "fills": [list(x) for x in self.eng.fills_log], "counts": dict(self.hour_counts)},
                                default=str))
        hours = max(0.0, (t_ms - self.t0) / 3.6e6)
        row = None
        if not res.empty:
            # paper keeps markets with a pool or carried inventory; a market whose pool rate fell to 0 during the
            # hour but that filled is kept too, so its inventory is never lost from the state
            res = res[(res.rate_per_day > 0) | res.token.isin(init) | (res.left_yes > 1e-9) | (res.left_no > 1e-9)]
        if not res.empty:
            liq = self.state.setdefault("liq", {})
            for r in res.itertuples():
                if r.left_yes > 1e-9 or r.left_no > 1e-9:
                    self.state["pos"][r.token] = [r.left_yes, r.left_no, r.final_mid]
                    liq[r.token] = r.liq_value
                else:
                    self.state["pos"].pop(r.token, None)
                    liq.pop(r.token, None)
            det = res.assign(hour=self.hour, net=res.reward + res.pnl_mark)[
                ["hour", "token", "question", "rate_per_day", "reward", "pnl_mark", "net", "notional", "left_yes", "left_no"]]
            det = det[(det.reward > 0) | (det.notional > 0) | (det.left_yes + det.left_no > 0)]
            f = self.d / "markets.csv"
            det.to_csv(f, mode="a", header=not f.exists(), index=False)
            from .paper_rewards import _inv_liq, _inv_usd
            row = {"hour": self.hour, "run": "live_dry", "hours_covered": round(hours, 3),
                   "markets": int((res.rate_per_day > 0).sum()), "fills": fills,
                   "notional": round(float(res.notional.sum()), 2), "reward": round(float(res.reward.sum()), 4),
                   "reward_pes": round(float(res.reward_pes.sum()), 4), "reward_opt": round(float(res.reward_opt.sum()), 4),
                   "fill_pnl": round(float(res.pnl_mark.sum()), 4), "net": round(float(res.reward.sum() + res.pnl_mark.sum()), 4),
                   "net_pes": round(float(res.reward_pes.sum() + res.pnl_mark.sum()), 4), "mo60_c": float("nan"),
                   "inventory_usd": round(_inv_usd(self.state), 2), "inventory_liq": round(_inv_liq(self.state), 2),
                   "open_positions": len(self.state["pos"]),
                   "capital_bids": round(float(res.loc[res.rate_per_day > 0, "capital"].sum()), 0),
                   "rank_tag": self.rank_tag, "places": self.hour_counts["place"], "cancels": self.hour_counts["cancel"],
                   "invalid": self.hour_counts["invalid"], "merges": self.hour_counts["merge"],
                   "usdc": round(self.usdc(), 2)}
        if self.exit_n and row is None:          # an hour with exits but no market result: book the exits alone
            from .paper_rewards import _inv_liq, _inv_usd
            row = {"hour": self.hour, "run": "live_dry", "hours_covered": round(hours, 3), "markets": 0, "fills": 0,
                   "notional": 0.0, "reward": 0.0, "reward_pes": 0.0, "reward_opt": 0.0, "fill_pnl": 0.0, "net": 0.0,
                   "net_pes": 0.0, "mo60_c": float("nan"), "inventory_usd": round(_inv_usd(self.state), 2),
                   "inventory_liq": round(_inv_liq(self.state), 2), "open_positions": len(self.state["pos"]),
                   "capital_bids": 0.0, "rank_tag": self.rank_tag, "places": self.hour_counts["place"],
                   "cancels": self.hour_counts["cancel"], "invalid": self.hour_counts["invalid"],
                   "merges": self.hour_counts["merge"], "usdc": round(self.usdc(), 2)}
        if row is not None:
            if self.prof.get("exit_unrec_h"):
                for k in ("fill_pnl", "net", "net_pes"):
                    row[k] = round(row[k] + self.exit_pnl, 4)
                row["exits"], row["exit_pnl"] = self.exit_n, round(self.exit_pnl, 4)
            f = self.d / "ledger.csv"
            new = pd.DataFrame([row])
            if f.exists() and f.read_text().split("\n", 1)[0].split(",") != list(new.columns):
                pd.concat([pd.read_csv(f, dtype={"hour": str}), new], ignore_index=True).to_csv(f, index=False)
            else:
                new.to_csv(f, mode="a", header=not f.exists(), index=False)
            print(f"[{self.name}] {self.hour} booked: reward ${row['reward']:.2f}, fill PnL ${row['fill_pnl']:.2f}, "
                  f"net ${row['net']:.2f}, {row['places']} places / {row['cancels']} cancels", flush=True)
        self.state["done"].append(self.hour)
        self.save()
        self.hour = None
        return row

    def save(self) -> None:
        f = self.d / "state.json"
        tmp = f.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state))
        tmp.replace(f)

    def close(self) -> None:
        if self._intent_f:
            self._intent_f.close()
            self._intent_f = None


# ---------------------------------------------------------------- the feed and the clock
class LiveMaker:
    def __init__(self, profiles: list[str], out: Path = OUT, hours: float | None = None, window: float = WINDOW,
                 delay_ms: int = DELAY_MS, rank_base: str = RANK_BASE, full_hours: int | None = None):
        self.out = out
        out.mkdir(parents=True, exist_ok=True)
        self.http = Http(error_log=out / "http_errors.jsonl")
        self.accounts = [Account(p, PROFILES[p], out / p, feed=self) for p in profiles]
        self.window, self.delay_ms, self.rank_base = window, delay_ms, rank_base
        self.stop_at = time.time() + hours * 3600 if hours else None
        # full_hours = N: stop right after N whole UTC hours (the partial hour at the start is a warm-up)
        self.stop_hour_ms = ((int(time.time() * 1000) // 3_600_000 + 1 + full_hours) * 3_600_000) if full_hours else 0
        self.heap: list = []
        self.seq = 0
        self.lag_ms: float | None = None          # EMA of receive time minus server timestamp
        self.watermark = 0
        self.next_hour_ms = 0
        self.first_of: dict[str, str] = {}       # both tokens of every quoted market -> its first token
        self.tick: dict[str, float] = {}
        self.min_order: dict[str, float] = {}
        self.meta: dict = {}
        self.rank: dict = {}
        self.rank_tag = None
        self.ws_tokens: frozenset = frozenset()
        self.ws_tasks: list[asyncio.Task] = []
        self.stopping = asyncio.Event()
        self.stats = Counter()
        self.lag_sum = 0.0
        self.lag_n = 0

    # ------------------------------------------------ reference data
    def refresh_meta(self) -> int:
        from .recorder import select_reward_markets
        rows = select_reward_markets(self.http, time.time(), 10_000, pages=3)
        meta = {}
        for r in rows:
            r = dict(r, tick=None)
            for t in r["tokens"]:
                meta[t] = r
        self.meta = meta
        return len(rows)

    def refresh_rank(self) -> bool:
        """Newest paper ranking from GitHub and the hour it was computed on (the last hour in paper/state.json)."""
        rank = requests.get(self.rank_base + "ranking.json", timeout=30).json()
        st = requests.get(self.rank_base + "state.json", timeout=30).json()
        tag = (st.get("done") or [None])[-1]
        changed = tag != self.rank_tag
        if rank:
            self.rank, self.rank_tag = rank, tag
        return changed

    def fetch_book_info(self, tokens: list[str]) -> None:
        """Exchange minimum order size and tick of new tokens (public REST order book)."""
        for t in tokens:
            if t in self.min_order:
                continue
            try:
                b = self.http.get(CLOB_API + "/book", {"token_id": t}, limiter="data", retries=3, timeout=20)
                self.min_order[t] = _f(b.get("min_order_size")) if b.get("min_order_size") else DEFAULT_MIN_ORDER
                if b.get("tick_size"):
                    self.tick.setdefault(t, _f(b["tick_size"]))
            except Exception as e:  # noqa: BLE001 - a missing book only loses the size check
                self.min_order[t] = DEFAULT_MIN_ORDER
                self._health({"event": "book_info_error", "token": t[-8:], "error": str(e)[:200]})

    # ------------------------------------------------ hours
    def roll_hour(self, t_ms: int) -> None:
        """Close the running hour of every account at t_ms and open the next one."""
        for a in self.accounts:
            if a.hour is not None:
                a.close_hour(t_ms)
        if self.stop_hour_ms and t_ms >= self.stop_hour_ms:
            self.next_hour_ms = 0
            self._health({"event": "full_hours_done", "at": hour_key(t_ms)})
            self.stopping.set()
            return
        key = hour_key(t_ms)
        for a in self.accounts:
            a.open_hour(key, t_ms, self.rank, self.rank_tag, self.meta)
        self.next_hour_ms = (int(t_ms) // 3_600_000 + 1) * 3_600_000
        self._update_tokens()

    def _update_tokens(self) -> None:
        first_of = {}
        for a in self.accounts:
            for tid, m in a.eng.firsts.items():
                if tid in a.eng.st:
                    for t in m.get("tokens") or [tid]:
                        first_of[t] = tid
        self.first_of = first_of

    # ------------------------------------------------ event processing
    def clock_ms(self) -> float:
        return time.time() * 1000 - (self.lag_ms or 0.0)

    def push(self, rt: float, x: dict) -> None:
        if x.get("event_type") == "book" and x.get("tick_size"):
            self.tick[x.get("asset_id")] = _f(x["tick_size"])
        elif x.get("event_type") == "tick_size_change":
            self.tick[x.get("asset_id")] = _f(x.get("new_tick_size"))
            self._health({"event": "tick_size_change", **{k: x.get(k) for k in ("asset_id", "old_tick_size", "new_tick_size")}})
        evs = events_from_message(x, rt, self.first_of, self.window)
        if not evs:
            return
        lag = rt * 1000 - evs[0][0]
        self.lag_ms = lag if self.lag_ms is None else 0.98 * self.lag_ms + 0.02 * lag
        self.lag_sum += lag
        self.lag_n += 1
        for e in evs:
            if e[1] == 2:                        # prints are matched against level decreases up to 1.5 s later
                for a in self.accounts:
                    if e[2] in a.eng.st:
                        a.eng.add_print(e[2], e[4], e[0], e[5])
            self.seq += 1
            heapq.heappush(self.heap, (e[0], e[1], self.seq, e))

    def process(self, now_ms: float | None = None) -> int:
        """Run every event older than the delay through the engines, in server-time order."""
        release = (self.clock_ms() if now_ms is None else now_ms) - self.delay_ms
        n = 0
        while self.heap and self.heap[0][0] <= release:
            _, _, _, (ts, k, tid, side, px, sz, rt, sbb, sba, check) = heapq.heappop(self.heap)
            if self.next_hour_ms and ts >= self.next_hour_ms:
                self.roll_hour(self.next_hour_ms)
            if self.stopping.is_set() and not self.next_hour_ms:
                break
            if ts < self.watermark:              # arrived after later events were processed
                if k != 1:                       # a snapshot carries an older timestamp by design: not counted
                    self.stats["late"] += 1
                ts = self.watermark
            self.watermark = ts
            checked = False
            for a in self.accounts:
                s = a.eng.st.get(tid)
                if s is None:
                    continue
                a.eng.on_event(tid, ts, k, side, px, sz, rt)
                if check and not checked:
                    checked = True
                    bb, ba = s.best()
                    self.stats["book_checks"] += 1
                    if not (_same(bb, sbb) and _same(ba, sba)):
                        self.stats["book_mismatch"] += 1
            n += 1
        if self.next_hour_ms and release >= self.next_hour_ms:
            self.roll_hour(self.next_hour_ms)
        self.stats["events"] += n
        return n

    def prune_prints(self) -> None:
        cut = self.watermark - PRINT_KEEP_MS
        for a in self.accounts:
            for tid, lv in list(a.eng.prints.items()):
                if tid not in a.eng.st:
                    del a.eng.prints[tid]
                    continue
                for p, arr in list(lv.items()):
                    i = 0
                    while i < len(arr) and arr[i][0] < cut:
                        i += 1
                    if i == len(arr):
                        del lv[p]
                    elif i:
                        del arr[:i]

    # ------------------------------------------------ async jobs
    async def _shard(self, toks: list[str]) -> None:
        import websockets
        backoff = 1.0
        while not self.stopping.is_set():
            try:
                async with websockets.connect(WS_URL, ping_interval=None, max_size=None, open_timeout=20) as ws:
                    await ws.send(json.dumps({"assets_ids": toks, "type": "market"}))
                    backoff = 1.0
                    last_ping = time.monotonic()
                    while not self.stopping.is_set():
                        try:
                            msg = await asyncio.wait_for(ws.recv(), timeout=PING_S)
                        except asyncio.TimeoutError:
                            msg = None
                        if time.monotonic() - last_ping >= PING_S:
                            await ws.send("PING")
                            last_ping = time.monotonic()
                        if msg is None or msg == "PONG":
                            continue
                        rt = time.time()
                        try:
                            data = _loads(msg)
                        except ValueError:
                            continue
                        for x in data if isinstance(data, list) else [data]:
                            if isinstance(x, dict):
                                self.stats["msgs"] += 1
                                self.push(rt, x)
            except asyncio.CancelledError:
                return
            except Exception as e:  # noqa: BLE001 - reconnect on any socket failure
                self.stats["reconnects"] += 1
                self._health({"event": "ws_error", "error": str(e)[:300]})
            await asyncio.sleep(min(backoff, 30))
            backoff *= 2

    async def _feed_loop(self) -> None:
        while not self.stopping.is_set():
            try:
                await self._feed_step()
            except Exception as e:  # noqa: BLE001
                self._health({"event": "feed_error", "error": repr(e)[:300]})
            await self._sleep(1.0)

    async def _feed_step(self) -> None:
        want = frozenset(self.first_of)
        if want != self.ws_tokens:
            for t in self.ws_tasks:
                t.cancel()
            await asyncio.gather(*self.ws_tasks, return_exceptions=True)
            toks = sorted(want)
            self.ws_tasks = [asyncio.create_task(self._shard(toks[i:i + SHARD_TOKENS]))
                             for i in range(0, len(toks), SHARD_TOKENS)]
            self.ws_tokens = want
            self._health({"event": "subscribe", "tokens": len(toks), "shards": len(self.ws_tasks)})
            new = [t for t in toks if t not in self.min_order]
            if new:
                await asyncio.to_thread(self.fetch_book_info, new)

    async def _process_loop(self) -> None:
        last_prune = time.monotonic()
        errors = 0
        while not self.stopping.is_set():
            try:
                self.process()
                if time.monotonic() - last_prune > 60:
                    self.prune_prints()
                    last_prune = time.monotonic()
                errors = 0
            except Exception as e:  # noqa: BLE001 - log, keep the feed alive, stop after repeated failures
                import traceback
                errors += 1
                self._health({"event": "process_error", "error": repr(e)[:300], "trace": traceback.format_exc()[-1500:]})
                print(f"[{_now()}] process error: {e!r}", flush=True)
                if errors >= 20:
                    self._health({"event": "giving_up", "reason": "20 processing errors in a row"})
                    self.stopping.set()
            await asyncio.sleep(0.05)

    async def _meta_loop(self) -> None:
        while not self.stopping.is_set():
            await self._sleep(META_REFRESH_S)
            try:
                n = await asyncio.to_thread(self.refresh_meta)
                for a in self.accounts:
                    for tid in list(a.eng.st):
                        if tid in self.meta:
                            a.eng.update_meta(tid, self.meta[tid])
                self._health({"event": "meta", "pools": n})
            except Exception as e:  # noqa: BLE001
                self._health({"event": "meta_error", "error": str(e)[:300]})

    async def _rank_loop(self) -> None:
        while not self.stopping.is_set():
            await self._sleep(RANK_REFRESH_S)
            try:
                if await asyncio.to_thread(self.refresh_rank):
                    self._health({"event": "ranking", "tag": self.rank_tag, "markets": len(self.rank)})
            except Exception as e:  # noqa: BLE001
                self._health({"event": "rank_error", "error": str(e)[:300]})

    def _rtt(self) -> float | None:
        """Network round trip to the exchange API in ms: best of 3 GETs of the public /time endpoint over one
        kept-alive connection, like the one an order client would hold. No key, no order."""
        if not hasattr(self, "_rtt_s"):
            self._rtt_s = requests.Session()
        best = None
        for _ in range(3):
            t = time.perf_counter()
            try:
                self._rtt_s.get(CLOB_API + "/time", timeout=10).raise_for_status()
            except Exception:  # noqa: BLE001
                continue
            ms = (time.perf_counter() - t) * 1000
            best = ms if best is None else min(best, ms)
        return best

    async def _health_loop(self) -> None:
        while not self.stopping.is_set():
            await self._sleep(60)
            try:
                self.rtt_ms = await asyncio.to_thread(self._rtt)
            except Exception:  # noqa: BLE001
                self.rtt_ms = None
            try:
                self._minute()
            except Exception as e:  # noqa: BLE001
                self._health({"event": "health_error", "error": repr(e)[:300]})
            if (self.out / "STOP").exists() or (self.stop_at and time.time() >= self.stop_at):
                self.stopping.set()

    def _minute(self) -> None:
        st = self.stats
        rec = {"event": "minute", "msgs": st["msgs"], "events": st["events"], "late": st["late"],
               "reconnects": st["reconnects"], "book_checks": st["book_checks"], "book_mismatch": st["book_mismatch"],
               "lag_ms": round(self.lag_sum / self.lag_n, 1) if self.lag_n else None, "queue": len(self.heap),
               "tokens": len(self.ws_tokens), "ranking": self.rank_tag,
               "rtt_ms": round(self.rtt_ms, 1) if getattr(self, "rtt_ms", None) else None, "accounts": {}}
        for a in self.accounts:
            res, usdc = a.reserved_usd(), a.usdc()
            a.eng.cash_free = usdc                       # cash limit: resting buys must fit in the (shadow) balance
            if res > usdc + 1e-6:
                a.counts["over_balance_min"] += 1
                a.hour_counts["over_balance_min"] += 1
            rec["accounts"][a.name] = {"markets": len(a.eng.st), "open_orders": len(a.open),
                                       "reserved_usd": round(res, 2), "usdc": round(usdc, 2),
                                       "inventory_usd": round(a.inv_usd(), 2), **dict(a.counts)}
            a.counts = Counter()
        self._health(rec)
        self.write_status()
        print(f"[{_now()}] {st['msgs']} msgs, {st['events']} events, lag {rec['lag_ms']} ms, "
              f"book mismatch {st['book_mismatch']}/{st['book_checks']}, "
              + "; ".join(f"{k}: {v['markets']} mkts {v['open_orders']} orders ${v['reserved_usd']:.0f} reserved"
                          for k, v in rec["accounts"].items()), flush=True)
        self.stats = Counter()
        self.lag_sum, self.lag_n = 0.0, 0

    async def _sleep(self, s: float) -> None:
        try:
            await asyncio.wait_for(self.stopping.wait(), timeout=s)
        except asyncio.TimeoutError:
            pass

    def _health(self, rec: dict) -> None:
        rec = {"rt": round(time.time(), 3), **rec}
        with open(self.out / "health.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, separators=(",", ":"), default=str) + "\n")

    def write_status(self) -> None:
        L = ["# Live engine, dry run (no orders sent)", "",
             f"Updated {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC. Ranking from paper hour {self.rank_tag}. "
             f"Feed: {len(self.ws_tokens)} tokens.", ""]
        for a in self.accounts:
            led = a.d / "ledger.csv"
            L += [f"## {a.name}: {a.prof['label']} (paper twin `{a.prof['paper_twin']}`)", "",
                  f"- Now: {len(a.eng.st)} markets ({len(a.pick)} picked), {len(a.open)} open orders, "
                  f"${a.reserved_usd():,.0f} reserved, shadow USDC ${a.usdc():,.2f}, inventory ${a.inv_usd():,.2f} at mid.",
                  f"- Invalid placements so far: {dict(a.issues) or 'none'}."]
            if led.exists():
                d = pd.read_csv(led)
                L += [f"- Booked hours: {len(d)} ({d.hours_covered.sum():.1f} h). Reward ${d.reward.sum():,.2f} "
                      f"(pessimistic ${d.reward_pes.sum():,.2f}), shadow fill PnL ${d.fill_pnl.sum():,.2f}, "
                      f"net ${d.net.sum():,.2f}. Places {int(d.places.sum())}, cancels {int(d.cancels.sum())}."]
            L.append("")
        (self.out / "STATUS.md").write_text("\n".join(L), encoding="utf-8")

    async def run(self) -> None:
        assert not SENDS_ORDERS
        print(f"[{_now()}] live maker (dry run) starting: {', '.join(a.name for a in self.accounts)}", flush=True)
        await asyncio.to_thread(self.refresh_meta)
        await asyncio.to_thread(self.refresh_rank)
        self._health({"event": "start", "profiles": [a.name for a in self.accounts], "ranking": self.rank_tag,
                      "pools": len({m["condition_id"] for m in self.meta.values()})})
        self.watermark = int(time.time() * 1000)
        self.roll_hour(self.watermark)
        jobs = [asyncio.create_task(j()) for j in (self._feed_loop, self._process_loop, self._meta_loop,
                                                   self._rank_loop, self._health_loop)]
        try:
            await self.stopping.wait()
        finally:
            self.shutdown()
            for t in jobs + self.ws_tasks:
                t.cancel()
            await asyncio.gather(*jobs, *self.ws_tasks, return_exceptions=True)

    def shutdown(self) -> None:
        if getattr(self, "_shut", False):
            return
        self._shut = True
        t = int(self.watermark or time.time() * 1000)
        for a in self.accounts:
            a.cancel_all(t, "shutdown")
            a.close_hour(t)
            a.close()
        self._health({"event": "stop"})
        self.write_status()
        print(f"[{_now()}] live maker stopped", flush=True)


def _same(a: float, b: float) -> bool:
    if a != a or b != b:
        return (a != a) and (b != b or b <= 0 or b >= 1)
    return abs(a - b) < 1e-9


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%H:%M:%S")


def main(profiles: str = "pilot1,pilot2", hours: float | None = None, out: Path | None = None,
         full_hours: int | None = None) -> None:
    names = [p.strip() for p in profiles.split(",") if p.strip()]
    for p in names:
        if p not in PROFILES:
            raise SystemExit(f"unknown profile {p}; known: {', '.join(PROFILES)}")
    out = out or OUT
    if (out / "STOP").exists():
        raise SystemExit(f"{out / 'STOP'} exists: remove it to start the engine")
    lm = LiveMaker(names, out, hours, full_hours=full_hours)
    try:
        asyncio.run(lm.run())
    except KeyboardInterrupt:
        lm.shutdown()
