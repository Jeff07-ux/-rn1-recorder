"""Two-sided maker simulator on the recorded order book (an RN1-style quoter plus improvements).

The bot quotes one market (condition) through its first token's book. The YES and NO books mirror
each other, so a NO bid at q is the first token's ask at 1 - q:
  - bid order: buys YES at the first token's best bid
  - ask order: buys NO, shown as an ask on the first token at 1 - (NO price)
A completed YES + NO pair is merged at once for $1.

Queue model (per resting order):
  - A new order becomes active `latency_ms` after the decision and joins the back of the queue:
    shares ahead = the level size at that moment.
  - When the level at our price shrinks by d, the part matched by trade prints within 1.5 s
    (on the first token at our price, or on the second token at 1 - our price) is trading; it
    first consumes the shares ahead of us, then fills us. The rest is cancellations, which remove
    shares ahead of us in proportion to their share of the level.
  - If the level disappears through trading, the rest of our order is filled.
  Our virtual orders are not in the recorded book, so they never move the market (an optimistic
  assumption at large size, irrelevant at 5-50 shares).

Strategy (one decision per market every `decide_ms`):
  - target bid = best bid, target ask = best ask (join the best on both sides, like RN1);
    `ticks_back` moves both away from the best by whole ticks.
  - an order whose price differs from its target is cancelled and re-placed (back of the queue).
  - inventory cap: stop bidding the side whose unpaired shares exceed `inv_cap`.
  - skew: with unpaired inventory, the heavy side quotes `skew_ticks` lower.
  - burst guard: when `burst_n` or more distinct markets of the same event print trades within
    `burst_ms`, pull every quote in that event for `pull_ms`.
  - jump guard: when the mid moves `jump_c` cents or more against the previous decision, pull
    quotes in that market for `pull_ms`.

Accounting: cash spent on fills; pairs merged at $1; leftover inventory marked at the final mid.
Maker rebate estimate: `rebate_bps` of filled notional (RN1 received about 0.19% of its maker
volume; set 0 to ignore). Mark-outs: mid 10 s and 60 s after each fill.
"""
from __future__ import annotations

import bisect
from collections import defaultdict, deque
from dataclasses import dataclass, field, replace
from pathlib import Path

import re

import numpy as np
import pandas as pd

from .bookfills import load
from .paths import REPORTS

TRADE_WIN_MS = 1500


# reward per quarter hour (2026-12-21, idea 6 research): when True, result rows carry reward_q0..q3 (the central
# reward earned in minutes 0-14, 15-29, 30-44 and 45-59 of the hour). Off by default: results stay unchanged.
QUARTER_REWARDS = False


@dataclass(frozen=True)
class Params:
    name: str = "rn1_clone"
    size: float = 20.0
    ticks_back: int = 0
    latency_ms: int = 300
    decide_ms: int = 1000
    inv_cap: float = 200.0
    skew_ticks: int = 0
    exit_ticks: int = 0           # with unpaired inventory, the side that pairs it off quotes this many ticks closer
    guard_usd: float = 0.0        # > 0: exit_ticks / stop_add act only while account inventory (unpaired, at mid)
                                  # is above this; they switch off again below half of it
    stop_add: bool = False        # while the guard is on, cancel the quote that would add to a market's unpaired side
    reduce_end_h: float = 0.0     # > 0: within this many hours of the market's end, quote only the side that
                                  # pairs off unpaired inventory (nothing once flat), to reach resolution paired
    mid_band: float = 0.0         # > 0: the same while the mid is below mid_band or above 1 - mid_band
    min_depth_mult: float = 0.0   # > 0: a quote that adds to unpaired inventory needs this many times the unpaired
                                  # position after the fill (shares) resting on the exit side within depth_ticks
    depth_ticks: int = 3          # of the best price, so the position can later be sold close to mid
    max_spread_ticks: int = 0     # > 0: no adding quotes while the spread is wider than this many ticks
    burst_n: int = 0              # 0 = off
    burst_ms: int = 2000
    jump_c: float = 0.0           # 0 = off
    pull_ms: int = 15000
    in_game_only: bool = False
    pre_game_only: bool = False
    rebate_bps: float = 19.0
    cancel_model: str = "prorata"  # cancels ahead of us: "prorata" (share of the level) or "back" (all behind us)
    trade_win_ms: int = 1500       # a level decrease is matched to prints within this window
    news_move_c: float = 0.0       # news filter (0 = off): a mid move of this many cents within news_window_ms
    news_window_ms: int = 300000   # in any market of an event pulls the whole event for news_cool_ms
    news_cool_ms: int = 1800000
    min_hours_to_end: float = 0.0  # skip markets that end within this many hours (known in advance)
    rewards: bool = False         # score our resting orders for liquidity rewards once a minute (hh:mm:30)
    event_cap_usd: float = 0.0    # > 0: while an event's unpaired inventory (at mid, all its markets) is above
                                  # this, its markets stop quoting the side that adds to their unpaired side
    cluster_cap_usd: float = 0.0  # the same for a cluster of events on one subject (cluster_key of the event slug)
    release_cutoff_h: float = 0.0  # > 0: markets on a scheduled data release (RELEASE_RE on the question) stop
                                   # quoting this many hours before their end date, which is the release time
    # research tests of 2026-12-20 (all off by default; see data/state/research_1220/RESULTS.md)
    cap_backoff_ticks: int = 0     # > 0: a side the inventory cap blocks quotes this many ticks further back instead
                                   # (a one-sided book scores 1/3 of the reward, or 0 outside 0.10-0.90), up to
                                   # one more order past the cap
    inv_cap_pscale: float = 0.0    # > 0: inventory cap = inv_cap x this x clip(sqrt(0.25 / (mid (1 - mid))), 1, 3):
                                   # the settlement risk of a position scales with mid (1 - mid) (Feil & Nendel 2026)
    flow_imb: float = 0.0          # > 0: one-sided flow filter (after Bartlett & O'Hara 2026): when the prints of the
                                   # last flow_win_ms are this one-sided, |buy - sell| / (buy + sell), with at least
                                   # flow_min_mult x our size traded, the side the flow trades against may only pair off
    flow_win_ms: int = 300000
    flow_min_mult: float = 3.0
    flow_lo: float = 0.0           # the flow filter acts only while flow_lo <= mid <= flow_hi
    flow_hi: float = 1.0
    # research tests of 2026-12-20, second set (cutting fill losses; all off by default, see data/state/fills_1220)
    pull_hod_lo: int = -1          # >= 0: from UTC hour pull_hod_lo to pull_hod_hi (both included) every market
    pull_hod_hi: int = -1          # quotes only the side that pairs off its unpaired inventory (time-of-day filter)
    fill_pause_ms: int = 0         # > 0: after a fill that adds to a market's unpaired side, that side may only
                                   # pair off for this long (informed sellers often split their orders)
    family_pull_ms: int = 0        # > 0: a jump-guard trigger or an adding fill in any market of a cluster
                                   # (cluster_key) makes every market of that cluster pair-only for this long
    rel_pair_h: float = -1.0       # >= 0: markets on a scheduled release (RELEASE_RE) quote only the pairing side from
                                   # this many hours before their end date on; the listed end date often comes before
                                   # the release itself (Colombia December decision: end 00:00, decision about 18:00)
    fav_ticks: int = 0             # favourite lean: while fav_lo <= price of the favourite <= fav_hi, the side that buys
    fav_lo: float = 0.7            # the longshot quotes fav_ticks further back (unless it pairs off inventory)
    fav_hi: float = 0.9
    front_q: float = 0.0           # queue-front joining: a side quotes at the best (no ticks_back) while the recorded
                                   # queue there is under front_q shares, or while our order there still has < front_q ahead
    big_usd: float = 0.0           # big-trade pull: prints in one direction adding up to big_usd within 2 s make the
    big_pull_ms: int = 7_200_000   # side they point against pair-only in that market for big_pull_ms
    fav_one: float = 0.0           # > 0: while the favourite trades fav_lo-fav_hi, quote only the side that buys the
                                   # favourite, at fav_one x size; the longshot-buying side only pairs off
    dip_lo: float = 0.0            # buy the dip: prints in one direction adding up to dip_lo..big_usd (or dip_hi) $
    dip_hi: float = 5000.0         # within 2 s make the side that trades against them quote at the best (no ticks
    dip_ms: int = 7_200_000        # back) for dip_ms: the price push of medium trades mostly fades
    no_add: bool = False           # one position a side (2026-12-22, farmer habits): a side never adds to unpaired shares
    scratch_c: float = 0.0         # > 0: with unpaired shares, the pairing side improves the best by one tick (or joins it),
                                   # for the unpaired size only, as long as that closes at most this many c below entry
    # instant hedge (2026-12-21, imitating the profitable reward farmers, data/state/wallets_1221): hedge_ms after a
    # fill, buy the other outcome at the best price on the book (walking levels up to hedge_max_c cents from the mid)
    # and merge the pair, so the book stays flat. The hedge is a taker trade: it pays the market's taker fee,
    # rate x p x (1 - p) per share (rate from FEE_RATE, hedge_fee_default where missing). Off by default.
    hedge: bool = False
    hedge_ms: int = 1000
    hedge_max_c: float = 3.0
    hedge_fee_default: float = 0.05
    hedge_after_ms: int = 0        # > 0 (timed hedge, without Params.hedge): an unpaired position waits this long for
                                   # passive pairing, then the rest is hedged as with Params.hedge (age counted from
                                   # the start of the replayed hour for positions carried in)
    hedge_cool_ms: int = 0         # > 0: after a fill the market quotes nothing for this long (busy markets churn
                                   # fill + hedge over and over and pay the spread and the fee each time)
    as_gamma: float = 0.0          # inventory shift (Avellaneda-Stoikov style): both quotes move by
                                   # as_gamma x (unpaired shares / size) x 1-minute mid variance (c^2) x 60 cents,
                                   # down when long YES, up when long NO, at most 2 ticks, never past the best


# Research hook (2026-12-20, weather test): first-token id -> (starts, ends) numpy arrays of sorted, non-overlapping
# time windows in ms during which the market quotes nothing (both sides pulled). Empty by default, so neither the
# replay nor the live engine changes unless a research run fills it (paper_rewards: PAPER_PULL_FILE).
PULL_WIN: dict = {}
# One-sided version (2026-12-20, informed-wallet test): first-token id -> windows as in PULL_WIN, per side. During a
# "bid" window the bid (buys YES) may only pair off unpaired NO; during an "ask" window the ask (buys NO) may only pair
# off unpaired YES. The other side quotes as usual. Empty by default (paper_rewards: PAPER_PULL_SIDE_FILE).
PULL_BID: dict = {}
PULL_ASK: dict = {}
FEE_RATE: dict = {}     # first token -> taker fee rate of the market (Gamma feeSchedule.rate), for Params.hedge
LEAN_BID: dict = {}     # first token -> (starts, ends) ms: that side quotes 1 more tick back (event fair price)
LEAN_ASK: dict = {}


def _in_pull(win, t: int) -> bool:
    i = int(np.searchsorted(win[0], t, side="right")) - 1
    return i >= 0 and t < win[1][i]


RELEASE_RE = re.compile(r"cpi|inflation|unemployment|gdp|jobs|payroll|consumer sentiment|home value|gas price|"
                        r"interest rate|rate cut|bps|jobless|pce|retail sales|\bism\b|\bpmi\b|decision", re.I)

CLUSTER_STOP = {"will", "who", "which", "what", "when", "how", "next", "the", "a", "an", "of", "in", "on", "to", "be",
                "by", "is", "die", "win", "first", "new"}


def cluster_key(event_slug: str) -> str:
    """Subject of an event: its first two slug words that are not question words or fillers, e.g.
    'who-will-die-in-avengers-doomsday-...' and 'avengers-doomsday-opening-weekend-box-office' both give
    'avengers-doomsday'. Deliberately coarse: unrelated events that share a subject are grouped too,
    which only makes the cap stricter."""
    words = [w for w in str(event_slug).lower().split("-") if w and w not in CLUSTER_STOP and not w.isdigit()]
    return "-".join(words[:2]) or str(event_slug)


@dataclass
class Order:
    price: float
    left: float
    ahead: float
    active_at: int
    dead_at: int = 0          # cancel requested: the order can still fill until this time (latency)
    oid: int = 0              # order id, set only when intents are logged (live_maker)


@dataclass
class MarketState:
    bids: dict = field(default_factory=dict)
    asks: dict = field(default_factory=dict)
    bid: Order | None = None
    ask: Order | None = None
    yes: float = 0.0
    no: float = 0.0
    cash: float = 0.0
    pairs: float = 0.0
    notional: float = 0.0
    next_decide: int = 0
    pulled_until: int = 0
    last_mid: float = float("nan")
    pend_bid: object = None   # order that replaces a cancelling one once the cancel lands
    pend_ask: object = None
    mids: deque = field(default_factory=deque)     # (t, mid) at decisions, for the news filter
    final_mid: float = float("nan")   # last valid mid seen (the book can empty out when a game ends)
    fills: list = field(default_factory=list)      # (t, side, price, size)
    next_sample: int = 0
    rw: float = 0.0           # reward $ earned (central), optimistic, pessimistic
    rw_opt: float = 0.0
    rw_pes: float = 0.0
    rw_q: list = field(default_factory=lambda: [0.0, 0.0, 0.0, 0.0])   # QUARTER_REWARDS: reward per quarter hour
    minutes: int = 0          # minutes sampled
    minutes_scored: int = 0   # minutes where we had a qualifying order
    flow: deque = field(default_factory=deque)     # (t, signed size) of prints, + = YES bought, for flow_imb
    flow_b: float = 0.0
    flow_s: float = 0.0
    pause_bid: int = 0        # fill_pause_ms: until this time the side may only pair off
    pause_ask: int = 0
    big_bid: int = 0          # big_usd: until this time the side may only pair off
    big_ask: int = 0
    pr_t: int = 0             # last print time, direction and summed $ (big_usd)
    pr_dir: int = 0
    pr_usd: float = 0.0
    dip_bid: int = 0          # dip_lo: until this time the side quotes at the best
    dip_ask: int = 0
    vol_t: int = 0            # as_gamma: minute of the last variance update, mid then, EWMA variance (c^2)
    vol_mid: float = float("nan")
    vol_var: float = 0.0
    entry: float = float("nan")       # scratch_c: average price paid for the unpaired shares (their own side)
    hedge_at: int = 0         # Params.hedge: time of the next hedge attempt (0 = nothing to hedge)
    hedge_n: int = 0          # hedge trades, shares bought, taker fees paid, cost against the mid ($)
    hedge_q: float = 0.0
    hedge_fee: float = 0.0
    hedge_slip: float = 0.0
    unp_since: int = 0        # Params.hedge_after_ms: time the market's position became unpaired (0 = flat)

    def best(self):
        bb = max(self.bids) if self.bids else np.nan
        ba = min(self.asks) if self.asks else np.nan
        return bb, ba


def _prints(book: pd.DataFrame, comp: dict, tokens: set) -> dict:
    """first-token id -> {price on the first token's book: sorted [(ts, size)]} from both tokens' prints."""
    tr = book[book["kind"] == 2]
    out: dict = defaultdict(lambda: defaultdict(list))
    for tid, t, p, s in zip(tr["token_id"], tr["ts_ms"], tr["price"], tr["size"]):
        if tid in tokens:
            out[tid][round(float(p), 4)].append([int(t), float(s)])
        elif comp.get(tid) in tokens:
            out[comp[tid]][round(1 - float(p), 4)].append([int(t), float(s)])
    for d in out.values():
        for v in d.values():
            v.sort()
    return out


def _take(pr: dict, price: float, t: int, want: float, win: int = TRADE_WIN_MS) -> float:
    """Consume up to `want` shares of not-yet-used print volume at `price` within +-win ms of t.
    Each print is used once, so one trade cannot explain several level decreases."""
    arr = pr.get(round(price, 4))
    if not arr or want <= 0:
        return 0.0
    i = bisect.bisect_left(arr, [t - win, -1.0])
    got = 0.0
    while i < len(arr) and arr[i][0] <= t + win and got < want:
        use = min(arr[i][1], want - got)
        arr[i][1] -= use
        got += use
        i += 1
    return got


def _consume(o: Order | None, level_before: float, d: float, traded: float, cancel_model: str = "prorata") -> float:
    """Apply a level decrease d (traded part = `traded`, rest = cancellations) to our order; returns shares filled.
    FIFO: trades eat the shares ahead of us first. Our order is virtual, so an emptied level does not fill us."""
    if o is None or d <= 0:
        return 0.0
    trade = min(d, traded)
    cancel = d - trade
    if cancel > 0 and level_before > 0 and cancel_model == "prorata":
        o.ahead = max(0.0, o.ahead - cancel * o.ahead / level_before)
    filled = 0.0
    if trade > 0:
        if trade > o.ahead:
            filled = min(o.left, trade - o.ahead)
            o.ahead = 0.0
        else:
            o.ahead -= trade
    o.ahead = min(o.ahead, max(0.0, level_before - d))      # never more ahead of us than the level holds
    o.left -= filled
    return filled


def reward_score(bids: dict, asks: dict, v_c: float, min_size: float, our_bid, our_ask):
    """Liquidity-reward score of one minute, from the recorded book (others) and our resting orders.
    our_bid / our_ask: (price, size) on the first token's book or None. Returns (us, others central,
    others optimistic, others pessimistic) or None when the book has no qualifying two-sided midpoint.
    Same formula as rewards._sample: S = ((v - s)/v)^2 x size, Qmin with c = 3 inside 0.10-0.90."""
    from .rewards import C
    bq = [p for p, z in bids.items() if z >= min_size]
    aq = [p for p, z in asks.items() if z >= min_size]
    if our_bid and our_bid[1] >= min_size:
        bq.append(our_bid[0])
    if our_ask and our_ask[1] >= min_size:
        aq.append(our_ask[0])
    if not bq or not aq or max(bq) >= min(aq):
        return None
    mid = (max(bq) + min(aq)) / 2

    def sc(d):
        return ((v_c - d) / v_c) ** 2 if d < v_c else 0.0

    q1 = sum(sc((mid - p) * 100) * z for p, z in bids.items() if z >= min_size)
    q2 = sum(sc((p - mid) * 100) * z for p, z in asks.items() if z >= min_size)
    inside = 0.10 <= mid <= 0.90

    def qmin(a, b):
        return max(min(a, b), max(a, b) / C) if inside else min(a, b)

    s1 = sc((mid - our_bid[0]) * 100) * our_bid[1] if our_bid and our_bid[1] >= min_size else 0.0
    s2 = sc((our_ask[0] - mid) * 100) * our_ask[1] if our_ask and our_ask[1] >= min_size else 0.0
    return qmin(s1, s2), qmin(q1, q2), max(q1, q2) / C, q1 + q2


def liquidation_value(yes: float, no: float, bids: dict, asks: dict) -> float:
    """What the position fetches if it is closed now against the recorded book (2026-12-19).
    Paired shares (min of YES and NO) merge into $1 each. The unpaired rest is sold level by level:
    YES into the bids, NO into the NO bids, which are the YES asks seen from the other side (price 1 - ask).
    Shares the book cannot absorb are valued at $0, so this is a floor, not an estimate."""
    paired = min(yes, no)
    val = paired
    left_y, left_n = yes - paired, no - paired
    for px in sorted(bids, reverse=True):
        if left_y <= 1e-9:
            break
        q = min(left_y, float(bids[px]))
        val += q * px
        left_y -= q
    for px in sorted(asks):
        if left_n <= 1e-9:
            break
        q = min(left_n, float(asks[px]))
        val += q * (1 - px)
        left_n -= q
    return float(val)


def _live_order(o: Order | None):
    """(price, size) of an order that rests in the book now, else None (for the reward score)."""
    return (o.price, o.left) if o is not None and o.ahead == o.ahead and o.left > 0 else None


class MakerEngine:
    """Event-driven core of the simulator: the book of each quoted market, our virtual orders, queue fills,
    the per-minute reward score and the quoting rules (the `decide` step). simulate() feeds it a recorded
    hour; rn1bot/live_maker.py feeds it the live market channel, so paper and live use the same rules.

    firsts: first-token id -> market metadata (the recorder's markets row) of every market quoted.
    prints: first-token id -> {price on the first token's book: sorted [[ts, size]]} (see _prints); trade
      volume is matched to level decreases from here. A live feed adds prints with add_print.
    init: first-token id -> (yes shares, no shares, mid) carried in, booked at that mid.
    reduce_only: markets that may only quote the side that pairs off their unpaired inventory.
    on_intent: optional callback, called with a dict for every order placement and cancel request."""

    def __init__(self, prm: Params, firsts: dict, prints: dict | None = None, init: dict | None = None,
                 reduce_only: set | None = None, on_intent=None, cash: float | None = None,
                 cash_prio: dict | None = None, active_sched: list | None = None, entry: dict | None = None):
        self.prm = prm
        # re-rank within the hour (2026-12-21, research switch, default off): active_sched = [(from_ms, set of first
        # tokens), ...] in time order. A market outside the set in force at time t only pairs off what it holds.
        self.active_sched = active_sched
        # cash limit (2026-12-21): with cash given, every resting buy reserves its cost (bid: price x size, ask: the
        # second token at 1 - price), and an order is placed only while the reserves of all markets fit in the cash
        # left (fills spend it, merges pay $1 a pair). The part of an order that pairs off held shares is a sale and
        # needs no cash. Pairing orders go first and may shrink to fit (5 shares or more); adding orders that do not
        # fit are not placed. None = no limit (the old behaviour).
        self.cash_free = cash
        self.reserved = 0.0
        self.r_of: dict = defaultdict(float)
        # cash by reward rank (2026-12-21, research switch, default off): cash_prio maps a market (first token) to
        # (rank, $ it needs). Before a market places an order, the part of the needs of every better-ranked market
        # that is not yet reserved is held back for them, so busy low-ranked markets cannot take the cash first.
        # Markets missing from cash_prio (held, not picked this hour) rank last.
        self.cash_prio = cash_prio
        self.reduce_only = set(reduce_only or ())
        self.prints = prints if prints is not None else defaultdict(lambda: defaultdict(list))
        self.on_intent = on_intent
        self.next_oid = 1
        self.st: dict[str, MarketState] = {}
        self.firsts: dict = {}
        self.ev_of, self.tick_of, self.gs_of, self.rate_of = {}, {}, {}, {}
        self.vmax_of, self.mins_of, self.end_of, self.rel_of = {}, {}, {}, {}
        self.size_of, self.cl_of, self.inv_val = {}, {}, {}
        self.event_prints = defaultdict(list)     # burst detection: per event, (ts, token) prints
        self.event_pull: dict = defaultdict(int)
        self.cl_pull: dict = defaultdict(int)     # family_pull_ms: cluster -> pair-only until this time
        self.guard = {"tot": 0.0, "on": False}    # account inventory (unpaired shares at the last mid)
        self.ev_inv: dict = defaultdict(float)    # event -> unpaired inventory at mid, for event_cap_usd
        self.cl_inv: dict = defaultdict(float)    # cluster -> the same, for cluster_cap_usd
        self.burst_ptr: dict = defaultdict(int)
        self.burst_win: dict = defaultdict(deque)
        self.snap_key: dict = {}
        self.fills_log: list = []
        st = {tid: MarketState() for tid in firsts}
        for tid, (y, n, m0) in (init or {}).items():
            if tid in st and m0 == m0:
                st[tid].yes, st[tid].no = float(y), float(n)
                st[tid].cash = -(y * m0 + n * (1 - m0))
                st[tid].final_mid = m0
                if y != n:          # scratch_c: carried average price, or the carried mid when it is not known
                    st[tid].entry = float((entry or {}).get(tid, m0 if y > n else 1 - m0))
        for tid, m in firsts.items():
            self.add_market(tid, m, st[tid])
        if prm.burst_n:
            for tid in firsts:
                for arr in self.prints.get(tid, {}).values():
                    for t, _ in arr:
                        self.event_prints[self.ev_of[tid]].append((t, tid))
            for v in self.event_prints.values():
                v.sort()

    # ------------------------------------------------ market set
    def add_market(self, tid: str, m: dict, s: MarketState | None = None) -> None:
        """Start quoting a market (first-token id tid, metadata m). s: its state, e.g. carried inventory."""
        s = s or MarketState()
        self.st[tid] = s
        self._set_meta(tid, m)
        v = (s.yes * s.final_mid + s.no * (1 - s.final_mid)) if s.final_mid == s.final_mid else 0.0
        self.inv_val[tid] = v
        self.guard["tot"] += v
        self.ev_inv[self.ev_of[tid]] += v
        self.cl_inv[self.cl_of[tid]] += v

    def _set_meta(self, tid: str, m: dict) -> None:
        prm = self.prm
        self.firsts[tid] = m
        self.ev_of[tid] = m.get("event_slug") or tid
        self.tick_of[tid] = float(m.get("tick") or 0.01)
        self.gs_of[tid] = m.get("game_start")
        self.rate_of[tid] = float(m.get("rate_per_day") or 0)
        self.vmax_of[tid] = float(m.get("rewards_max_spread") or 0)
        self.mins_of[tid] = float(m.get("rewards_min_size") or 0)
        e = pd.to_datetime(m.get("end_date"), utc=True, errors="coerce")
        self.end_of[tid] = e.timestamp() if e is not pd.NaT and e == e else float("inf")
        self.rel_of[tid] = bool(RELEASE_RE.search(str(m.get("question") or "")))
        self.size_of[tid] = max(prm.size, self.mins_of[tid]) if prm.rewards else prm.size
        self.cl_of[tid] = cluster_key(self.ev_of[tid])

    def update_meta(self, tid: str, m: dict) -> None:
        """Live use: new metadata for a quoted market (pool rate, minimum size), keeping its state. The event
        and cluster stay as they were, so the inventory sums stay consistent."""
        if tid not in self.st:
            return
        ev, cl = self.ev_of[tid], self.cl_of[tid]
        self._set_meta(tid, m)
        self.ev_of[tid], self.cl_of[tid] = ev, cl

    def remove_market(self, tid: str) -> MarketState | None:
        """Stop tracking a market (live use: it left the pick and is flat). Returns its final state."""
        s = self.st.pop(tid, None)
        if s is None:
            return None
        v = self.inv_val.pop(tid, 0.0)
        self.guard["tot"] -= v
        self.ev_inv[self.ev_of[tid]] -= v
        self.cl_inv[self.cl_of[tid]] -= v
        self.reduce_only.discard(tid)
        return s

    def add_print(self, tid: str, price: float, t: int, size: float) -> None:
        """Live feed: one trade print on the first token's price scale (keeps each list sorted by time)."""
        arr = self.prints[tid][round(float(price), 4)]
        if arr and arr[-1][0] > t:
            bisect.insort(arr, [int(t), float(size)])
        else:
            arr.append([int(t), float(size)])
        if self.prm.burst_n and tid in self.ev_of:
            self.event_prints[self.ev_of[tid]].append((int(t), tid))

    # ------------------------------------------------ orders
    def _intent(self, tid: str, t: int, side: str, action: str, o: Order) -> None:
        if self.on_intent is not None:
            self.on_intent({"t": t, "token": tid, "side": side, "action": action, "oid": o.oid,
                            "price": o.price, "size": o.left})

    def check_burst(self, e: str, t: int) -> None:
        prm = self.prm
        if not prm.burst_n:
            return
        arr, i, w = self.event_prints[e], self.burst_ptr[e], self.burst_win[e]
        while i < len(arr) and arr[i][0] <= t:
            w.append(arr[i])
            i += 1
        self.burst_ptr[e] = i
        while w and w[0][0] < t - prm.burst_ms:
            w.popleft()
        if len({x[1] for x in w}) >= prm.burst_n:
            self.event_pull[e] = t + prm.pull_ms

    def fill(self, s: MarketState, tid: str, t: int, side: str, price: float, q: float, oid: int = 0) -> None:
        if q <= 0:
            return
        cost = price if side == "yes" else 1 - price
        net0 = s.yes - s.no
        s.cash -= cost * q
        s.notional += cost * q
        if side == "yes":
            s.yes += q
        else:
            s.no += q
        m = min(s.yes, s.no)
        if m > 0:
            s.yes -= m
            s.no -= m
            s.cash += m
            s.pairs += m
        net1 = s.yes - s.no
        if abs(net1) < 1e-9:
            s.entry = float("nan")
        elif net0 * net1 <= 0:                                  # opened, or turned to the other side
            s.entry = cost
        elif abs(net1) > abs(net0):
            s.entry = (s.entry * abs(net0) + cost * q) / abs(net1)
        prm = self.prm
        if (prm.fill_pause_ms or prm.family_pull_ms) and abs(s.yes - s.no) > abs(net0) + 1e-9:   # an adding fill
            if prm.fill_pause_ms:
                if side == "yes":
                    s.pause_bid = t + prm.fill_pause_ms
                else:
                    s.pause_ask = t + prm.fill_pause_ms
            if prm.family_pull_ms:
                c = self.cl_of[tid]
                self.cl_pull[c] = max(self.cl_pull[c], t + prm.family_pull_ms)
        bb, ba = s.best()
        self.fills_log.append((tid, t, side, cost, q, (bb + ba) / 2 if bb < ba else np.nan))
        if self.on_intent is not None:
            self.on_intent({"t": t, "token": tid, "side": "bid" if side == "yes" else "ask", "action": "fill",
                            "oid": oid, "price": price, "size": q, "merged": m if m > 0 else 0.0})
        if self.cash_free is not None:
            self.cash_free += (m if m > 0 else 0.0) - cost * q
            self._reserve(tid, s)
        if prm.hedge and abs(s.yes - s.no) >= 0.01 and not s.hedge_at:
            s.hedge_at = t + prm.hedge_ms
        if prm.hedge_after_ms:
            s.unp_since = (s.unp_since or t) if abs(s.yes - s.no) >= 0.01 else 0
        if prm.hedge_cool_ms:
            s.pulled_until = max(s.pulled_until, t + prm.hedge_cool_ms)

    def _hedge(self, s: MarketState, tid: str, t: int) -> None:
        """Params.hedge: buy the other outcome of the unpaired shares at the book's best prices and merge."""
        prm = self.prm
        net = s.yes - s.no
        if abs(net) < 0.01:
            s.hedge_at = 0
            return
        bb, ba = s.best()
        if not (bb < ba):
            s.hedge_at = t + 1000
            return
        mid = (bb + ba) / 2
        lim = prm.hedge_max_c / 100 + 1e-9
        want, got, cost, slip = abs(net), 0.0, 0.0, 0.0
        if net > 0:      # long YES: buy NO, which takes the YES bids (NO costs 1 - bid)
            for p in sorted(s.bids, reverse=True):
                if mid - p > lim or got >= want - 1e-9:
                    break
                q = min(s.bids[p], want - got)
                got, cost, slip = got + q, cost + (1 - p) * q, slip + (mid - p) * q
        else:            # long NO: buy YES from the asks
            for p in sorted(s.asks):
                if p - mid > lim or got >= want - 1e-9:
                    break
                q = min(s.asks[p], want - got)
                got, cost, slip = got + q, cost + p * q, slip + (p - mid) * q
        q = int(got * 100 + 1e-6) / 100
        if q < 0.01:
            s.hedge_at = t + 1000
            return
        cost, slip = cost * q / got, slip * q / got
        avg = cost / q
        fee = FEE_RATE.get(tid, prm.hedge_fee_default) * avg * (1 - avg) * q
        s.cash -= cost + fee
        if net > 0:
            s.no += q
        else:
            s.yes += q
        m = min(s.yes, s.no)
        if m > 0:
            s.yes -= m
            s.no -= m
            s.cash += m
            s.pairs += m
        s.hedge_n += 1
        s.hedge_q += q
        s.hedge_fee += fee
        s.hedge_slip += slip
        if self.on_intent is not None:
            self.on_intent({"t": t, "token": tid, "side": "ask" if net > 0 else "bid", "action": "hedge", "oid": 0,
                            "price": avg, "size": q, "fee": fee, "merged": m if m > 0 else 0.0})
        if self.cash_free is not None:
            self.cash_free += (m if m > 0 else 0.0) - cost - fee
            self._reserve(tid, s)
        s.hedge_at = t + 1000 if abs(s.yes - s.no) >= 0.01 else 0
        if not s.hedge_at:
            s.unp_since = 0

    @staticmethod
    def _side_cost(s: MarketState, side: str) -> float:
        """Cash a side's orders hold on the exchange: the live order (also while its cancel is in flight) or its
        replacement waiting behind that cancel, whichever is larger. The part that pairs off held shares is a sale of
        those shares (a bid that pairs NO sells NO at 1 - p, an ask that pairs YES sells YES at p) and holds no cash."""
        out = 0.0
        held = s.no if side == "bid" else s.yes
        for o in (getattr(s, side), getattr(s, "pend_" + side)):
            if o is not None and o.left > 0:
                out = max(out, (o.price if side == "bid" else 1 - o.price) * max(o.left - held, 0.0))
        return out

    def _reserve(self, tid: str, s: MarketState) -> None:
        r = self._side_cost(s, "bid") + self._side_cost(s, "ask")
        self.reserved += r - self.r_of[tid]
        self.r_of[tid] = r

    def set_side(self, s: MarketState, side: str, t: int, new, tid: str = "") -> None:
        """Replace or cancel our order on one side. A live order is not removed at once: the cancel
        reaches the exchange latency_ms later, and until then the order can still be filled."""
        o = getattr(s, side)
        live = o is not None and o.ahead == o.ahead and o.left > 0
        if self.on_intent is not None:
            # orders this call drops that were already sent: a live order (unless its cancel is in flight), a
            # placed order not yet active, and a replacement waiting behind a cancel in flight
            if live:
                gone = [getattr(s, "pend_" + side)] if o.dead_at else [o]
            else:
                gone = [o if o is not None and o.left > 0 and not o.dead_at else None, getattr(s, "pend_" + side)]
            for g in gone:
                if g is not None and g is not new:
                    self._intent(tid, t, side, "cancel", g)
            if new is not None:
                if not new.oid:
                    new.oid = self.next_oid
                    self.next_oid += 1
                self._intent(tid, t, side, "place", new)
        if not live:
            setattr(s, side, new)
            setattr(s, "pend_" + side, None)
            return
        if not o.dead_at:
            o.dead_at = t + self.prm.latency_ms
        setattr(s, "pend_" + side, new)

    @staticmethod
    def current(s: MarketState, side: str):
        o = getattr(s, side)
        return getattr(s, "pend_" + side) if o is not None and o.dead_at else o

    # ------------------------------------------------ quoting rules
    def decide(self, s: MarketState, tid: str, t: int) -> None:
        self._decide(s, tid, t)
        if self.cash_free is not None:
            self._reserve(tid, s)

    def _active(self, t: int) -> set:
        cur = self.active_sched[0][1]
        for t0, toks in self.active_sched:
            if t0 > t:
                break
            cur = toks
        return cur

    def _decide(self, s: MarketState, tid: str, t: int) -> None:
        prm = self.prm
        set_side = self.set_side
        ev_of = self.ev_of
        bb, ba = s.best()
        if not (bb < ba):
            set_side(s, "bid", t, None, tid)
            set_side(s, "ask", t, None, tid)
            return
        mid = (bb + ba) / 2
        tk = self.tick_of[tid]
        if prm.jump_c and s.last_mid == s.last_mid and abs(mid - s.last_mid) * 100 >= prm.jump_c:
            s.pulled_until = t + prm.pull_ms
            if prm.family_pull_ms:
                c = self.cl_of[tid]
                self.cl_pull[c] = max(self.cl_pull[c], t + prm.family_pull_ms)
        s.last_mid = mid
        if prm.news_move_c:
            s.mids.append((t, mid))
            while s.mids and s.mids[0][0] < t - prm.news_window_ms:
                s.mids.popleft()
            lo = min(m for _, m in s.mids)
            hi = max(m for _, m in s.mids)
            if (hi - lo) * 100 >= prm.news_move_c:
                e = ev_of[tid]
                self.event_pull[e] = max(self.event_pull[e], t + prm.news_cool_ms)
        end_of = self.end_of
        if (prm.min_hours_to_end and end_of[tid] - t / 1000 < prm.min_hours_to_end * 3600) or \
                (prm.release_cutoff_h and self.rel_of[tid] and end_of[tid] - t / 1000 < prm.release_cutoff_h * 3600):
            set_side(s, "bid", t, None, tid)
            set_side(s, "ask", t, None, tid)
            return
        gs = self.gs_of[tid]
        live = bool(gs and t / 1000 >= gs)
        off = (prm.in_game_only and not live) or (prm.pre_game_only and live)
        pw = PULL_WIN.get(tid) if PULL_WIN else None
        if off or t < s.pulled_until or t < self.event_pull[ev_of[tid]] or (pw is not None and _in_pull(pw, t)):
            set_side(s, "bid", t, None, tid)
            set_side(s, "ask", t, None, tid)
            return
        net = s.yes - s.no
        v = s.yes * mid + s.no * (1 - mid)
        guard, inv_val = self.guard, self.inv_val
        guard["tot"] += v - inv_val[tid]
        self.ev_inv[ev_of[tid]] += v - inv_val[tid]
        self.cl_inv[self.cl_of[tid]] += v - inv_val[tid]
        inv_val[tid] = v
        if prm.guard_usd:
            if guard["tot"] > prm.guard_usd:
                guard["on"] = True
            elif guard["tot"] < prm.guard_usd / 2:
                guard["on"] = False
        active = guard["on"] if prm.guard_usd else True
        ex = prm.exit_ticks if active else 0
        tbk = tka = prm.ticks_back
        if prm.front_q:
            o = self.current(s, "bid")
            if s.bids.get(bb, 0.0) < prm.front_q or (o is not None and abs(o.price - bb) < 1e-9 and o.ahead == o.ahead
                                                      and o.ahead < prm.front_q):
                tbk = 0
            o = self.current(s, "ask")
            if s.asks.get(ba, 0.0) < prm.front_q or (o is not None and abs(o.price - ba) < 1e-9 and o.ahead == o.ahead
                                                      and o.ahead < prm.front_q):
                tka = 0
        if prm.dip_lo:
            if t < s.dip_bid:
                tbk = 0
            if t < s.dip_ask:
                tka = 0
        if prm.fav_ticks:
            if prm.fav_lo <= mid <= prm.fav_hi and net < 1:          # YES is the favourite: the ask buys the longshot
                tka += prm.fav_ticks
            if 1 - prm.fav_hi <= mid <= 1 - prm.fav_lo and net > -1:  # NO is the favourite: the bid buys the longshot
                tbk += prm.fav_ticks
        if LEAN_BID or LEAN_ASK:                 # event fair price (basket): lean away from the rich side
            w = LEAN_BID.get(tid)
            if w is not None and net > -1 and _in_pull(w, t):
                tbk += 1
            w = LEAN_ASK.get(tid)
            if w is not None and net < 1 and _in_pull(w, t):
                tka += 1
        tb = round(bb - tbk * tk - (prm.skew_ticks * tk if net > 0 else 0)
                   + (ex * tk if net <= -1 else 0), 4)
        ta = round(ba + tka * tk + (prm.skew_ticks * tk if net < 0 else 0)
                   - (ex * tk if net >= 1 else 0), 4)
        if prm.as_gamma:
            m_ = t // 60000
            if m_ != s.vol_t:
                if s.vol_mid == s.vol_mid:
                    d_ = (mid - s.vol_mid) * 100
                    s.vol_var = 0.9 * s.vol_var + 0.1 * d_ * d_ / max(m_ - s.vol_t, 1)
                s.vol_t, s.vol_mid = m_, mid
            sh = prm.as_gamma * (net / max(self.size_of[tid], 1.0)) * s.vol_var * 60 / (tk * 100)
            sh = int(round(max(-2.0, min(2.0, sh))))
            if sh:
                tb = round(min(tb - sh * tk, bb), 4)
                ta = round(max(ta - sh * tk, ba), 4)
        if ex:                                 # the exit quote may reach the best but never cross the book
            tb, ta = min(tb, round(ba - tk, 4)), max(ta, round(bb + tk, 4))
        cap = prm.inv_cap
        if prm.inv_cap_pscale:
            pq = mid * (1 - mid)
            cap = prm.inv_cap * prm.inv_cap_pscale * min(max((0.25 / pq) ** 0.5 if pq > 0 else 3.0, 1.0), 3.0)
        want_bid = net < cap and tb > 0
        want_ask = -net < cap and ta < 1
        if prm.cap_backoff_ticks:              # blocked by the cap alone: quote further back, one order at most
            if not want_bid and tb > 0 and net < cap + self.size_of[tid]:
                tb = round(tb - prm.cap_backoff_ticks * tk, 4)
                want_bid = tb > 0
            if not want_ask and ta < 1 and -net < cap + self.size_of[tid]:
                ta = round(ta + prm.cap_backoff_ticks * tk, 4)
                want_ask = ta < 1
        # cap_*: the side may only pair off, so its order is cut to the unpaired size (fix 2026-12-19: a full-size
        # pairing order overshot, opened the opposite position, and the market churned back and forth)
        cap_bid = cap_ask = False
        if prm.no_add or (prm.stop_add and prm.guard_usd and guard["on"]):
            want_bid = want_bid and net < 1    # bid buys YES: adds when YES is already unpaired
            want_ask = want_ask and net > -1   # ask buys NO: adds when NO is already unpaired
            cap_bid = cap_ask = True
        if prm.scratch_c and abs(net) >= 1 and s.entry == s.entry:
            if net > 0:                        # sell YES (our ask buys NO) at entry - scratch_c or better
                lim = round(np.ceil((s.entry - prm.scratch_c / 100) / tk - 1e-6) * tk, 4)
                if ba >= lim - 1e-9:
                    ta = min(ta, round(max(bb + tk, ba - tk, lim), 4))
                    cap_ask = True
            else:                              # long NO at entry: YES bought at 1 - entry breaks even
                lim = round(np.floor((1 - s.entry + prm.scratch_c / 100) / tk + 1e-6) * tk, 4)
                if bb <= lim + 1e-9:
                    tb = max(tb, round(min(ba - tk, bb + tk, lim), 4))
                    cap_bid = True
        if tid in self.reduce_only or \
                (self.active_sched and tid not in self._active(t)) or \
                (prm.reduce_end_h and end_of[tid] - t / 1000 < prm.reduce_end_h * 3600) or \
                (prm.mid_band and (mid < prm.mid_band or mid > 1 - prm.mid_band)) or \
                (prm.pull_hod_lo >= 0 and prm.pull_hod_lo <= (t // 3600000) % 24 <= prm.pull_hod_hi) or \
                (prm.family_pull_ms and t < self.cl_pull[self.cl_of[tid]]) or \
                (prm.rel_pair_h >= 0 and self.rel_of[tid] and end_of[tid] - t / 1000 < prm.rel_pair_h * 3600):
            # blocked market, near its end, near-decided, a pulled hour of the day, or its family recently hit:
            # only pair off what is already held
            want_bid = want_bid and net <= -1  # bid buys YES: pairs unpaired NO
            want_ask = want_ask and net >= 1   # ask buys NO: pairs unpaired YES
            cap_bid = cap_ask = True
        if PULL_BID or PULL_ASK:               # one-sided pull windows: that side pairs off only
            w = PULL_BID.get(tid)
            if w is not None and _in_pull(w, t):
                want_bid = want_bid and net <= -1
                cap_bid = True
            w = PULL_ASK.get(tid)
            if w is not None and _in_pull(w, t):
                want_ask = want_ask and net >= 1
                cap_ask = True
        if prm.big_usd:                        # after a big trade: the side it points against pairs off only
            if t < s.big_bid:
                want_bid = want_bid and net <= -1
                cap_bid = True
            if t < s.big_ask:
                want_ask = want_ask and net >= 1
                cap_ask = True
        one = 0                                # fav_one: 1 = only the bid (YES is the favourite), -1 = only the ask
        if prm.fav_one:
            if prm.fav_lo <= mid <= prm.fav_hi:
                one = 1
                want_ask = want_ask and net >= 1
                cap_ask = True
            elif 1 - prm.fav_hi <= mid <= 1 - prm.fav_lo:
                one = -1
                want_bid = want_bid and net <= -1
                cap_bid = True
        if prm.fill_pause_ms:                  # a side that just took an adding fill: pair off only, for a while
            if t < s.pause_bid:
                want_bid = want_bid and net <= -1
                cap_bid = True
            if t < s.pause_ask:
                want_ask = want_ask and net >= 1
                cap_ask = True
        if prm.max_spread_ticks and ba - bb > prm.max_spread_ticks * tk + 1e-9:
            want_bid = want_bid and net <= -1  # wide spread: only pair off
            want_ask = want_ask and net >= 1
            cap_bid = cap_ask = True
        size_of = self.size_of
        if prm.flow_imb:
            fq = s.flow
            while fq and fq[0][0] < t - prm.flow_win_ms:
                _, x = fq.popleft()
                if x > 0:
                    s.flow_b -= x
                else:
                    s.flow_s += x
            tot = s.flow_b + s.flow_s
            if prm.flow_lo <= mid <= prm.flow_hi and tot >= prm.flow_min_mult * size_of[tid] and \
                    abs(s.flow_b - s.flow_s) >= prm.flow_imb * tot:
                if s.flow_b > s.flow_s:        # takers buy YES (lift the asks): our ask, which buys NO, only pairs off
                    want_ask = want_ask and net >= 1
                    cap_ask = True
                else:                          # takers sell YES: our bid only pairs off
                    want_bid = want_bid and net <= -1
                    cap_bid = True
        if prm.min_depth_mult:
            sz = size_of[tid]
            # YES bought by our bid exits into the bids; NO bought by our ask exits into the YES asks
            dep_b = sum(q for p_, q in s.bids.items() if p_ >= bb - prm.depth_ticks * tk - 1e-9)
            dep_a = sum(q for p_, q in s.asks.items() if p_ <= ba + prm.depth_ticks * tk + 1e-9)
            if net > -1 and dep_b < prm.min_depth_mult * (max(net, 0.0) + sz):
                want_bid = False
            if net < 1 and dep_a < prm.min_depth_mult * (max(-net, 0.0) + sz):
                want_ask = False
            # a pairing order bigger than the unpaired position opens the other side: that overshoot must pass too
            if net <= -1 and dep_b < prm.min_depth_mult * max(sz + net, 0.0):
                cap_bid = True
            if net >= 1 and dep_a < prm.min_depth_mult * max(sz - net, 0.0):
                cap_ask = True
        if (prm.event_cap_usd and self.ev_inv[ev_of[tid]] > prm.event_cap_usd) or \
                (prm.cluster_cap_usd and self.cl_inv[self.cl_of[tid]] > prm.cluster_cap_usd):
            want_bid = want_bid and net < 1
            want_ask = want_ask and net > -1
            cap_bid = cap_ask = True
        q_bid = min(size_of[tid], -net) if cap_bid and net <= -1 else size_of[tid]
        q_ask = min(size_of[tid], net) if cap_ask and net >= 1 else size_of[tid]
        if one == 1 and not cap_bid:
            q_bid = size_of[tid] * prm.fav_one
        elif one == -1 and not cap_ask:
            q_ask = size_of[tid] * prm.fav_one
        # the exchange takes sizes in 0.01 shares: pairing orders after partial fills are rounded down (2026-12-21)
        q_bid = int(q_bid * 100 + 1e-6) / 100
        q_ask = int(q_ask * 100 + 1e-6) / 100
        want_bid = want_bid and q_bid >= 0.01
        want_ask = want_ask and q_ask >= 0.01
        if self.cash_free is not None:
            free = self.cash_free - (self.reserved - self.r_of[tid])
            if self.cash_prio:
                rk = self.cash_prio.get(tid, (1e9, 0.0))[0]
                free -= sum(max(need - self.r_of[u], 0.0) for u, (r, need) in self.cash_prio.items() if r < rk)
            for side in (("bid", "ask") if net <= -1 else ("ask", "bid")):   # the pairing side first
                if side == "bid":
                    want, unit, q, held = want_bid, tb, q_bid, s.no
                else:
                    want, unit, q, held = want_ask, 1 - ta, q_ask, s.yes
                if not want:
                    continue
                need = unit * max(q - held, 0.0)            # selling held shares needs no cash
                if need > free + 1e-9 and held < 1:            # an adding order that does not fit: not placed
                    want = False
                elif need > free + 1e-9:                      # a pairing order: shrink it to what the cash allows
                    q2 = held + (int(max(free, 0.0) / unit * 100) / 100 if unit > 0 else 0.0)
                    q2 = int(min(q, q2) * 100 + 1e-6) / 100
                    if q2 >= 5.0:
                        q = q2
                    else:
                        want = False
                if want:
                    free -= unit * max(q - held, 0.0)
                if side == "bid":
                    want_bid, q_bid = want, q
                else:
                    want_ask, q_ask = want, q
        for side, want, px, q in (("bid", want_bid, tb, q_bid), ("ask", want_ask, ta, q_ask)):
            o = self.current(s, side)
            if not want:
                set_side(s, side, t, None, tid)
            elif o is None or o.left <= 0 or abs(o.price - px) > 1e-9 or o.left > q + 1e-9:
                set_side(s, side, t, Order(px, q, float("nan"), t + prm.latency_ms), tid)

    # ------------------------------------------------ one book event
    def on_event(self, tid: str, t: int, k: int, side_v, px, sz, rtv) -> None:
        """One event of the first token's book: kind 0 = level delta, 1 = level of a snapshot, 2 = trade print
        (already on the first token's price scale). side_v 0 = bid, 1 = ask. rtv = receive time (snapshot key)."""
        s = self.st.get(tid)
        if s is None:
            return
        prm = self.prm
        for side in ("bid", "ask"):                # cancels that have reached the exchange
            o = getattr(s, side)
            if o is not None and o.dead_at and t >= o.dead_at:
                setattr(s, side, getattr(s, "pend_" + side))
                setattr(s, "pend_" + side, None)
        # activate pending orders (join the back of the queue)
        for o, lv in ((s.bid, s.bids), (s.ask, s.asks)):
            if o is not None and o.ahead != o.ahead and t >= o.active_at:
                o.ahead = lv.get(o.price, 0.0)
        if prm.hedge_after_ms and not s.hedge_at and abs(s.yes - s.no) >= 0.01:
            if not s.unp_since:
                s.unp_since = t
            elif t >= s.unp_since + prm.hedge_after_ms:
                s.hedge_at = t
        if s.hedge_at and t >= s.hedge_at:
            self._hedge(s, tid, t)
        if prm.rewards and self.rate_of[tid] > 0 and self.vmax_of[tid] > 0:
            if not s.next_sample:
                s.next_sample = (t // 60000 + 1) * 60000 + 30000
            while t >= s.next_sample:             # the book is unchanged since the last event: score it now
                s.minutes += 1
                r = reward_score(s.bids, s.asks, self.vmax_of[tid], self.mins_of[tid], _live_order(s.bid), _live_order(s.ask))
                if r and r[0] > 0:
                    us, cen, opt, pes = r
                    per_min = self.rate_of[tid] / 1440
                    s.rw += per_min * us / (us + cen)
                    s.rw_opt += per_min * us / (us + opt) if us + opt > 0 else 0
                    s.rw_pes += per_min * us / (us + pes)
                    if QUARTER_REWARDS:
                        s.rw_q[(s.next_sample // 900000) % 4] += per_min * us / (us + cen)
                    s.minutes_scored += 1
                s.next_sample += 60000
        prints = self.prints
        if k == 2:
            p, q = px, float(sz)
            if prm.flow_imb and s.last_mid == s.last_mid:   # quote rule against the mid of the last decision
                if p > s.last_mid + 1e-9:
                    s.flow.append((t, q))
                    s.flow_b += q
                elif p < s.last_mid - 1e-9:
                    s.flow.append((t, -q))
                    s.flow_s += q
            if (prm.big_usd or prm.dip_lo) and s.last_mid == s.last_mid and abs(p - s.last_mid) > 1e-9:
                dr = 1 if p > s.last_mid else -1          # 1 = YES bought
                usd = q * (p if dr > 0 else 1 - p)
                if dr == s.pr_dir and t - s.pr_t <= 2000:
                    s.pr_usd += usd
                else:
                    s.pr_dir, s.pr_usd = dr, usd
                s.pr_t = t
                if prm.dip_lo and prm.dip_lo <= s.pr_usd < (prm.big_usd or prm.dip_hi):
                    if dr > 0:
                        s.dip_ask = t + prm.dip_ms         # YES bought (medium): our ask sells into the push
                    else:
                        s.dip_bid = t + prm.dip_ms
                if prm.big_usd and s.pr_usd >= prm.big_usd:
                    s.dip_ask = s.dip_bid = 0
                    if dr > 0:
                        s.big_ask = t + prm.big_pull_ms    # YES bought big: our ask (buys NO) only pairs off
                    else:
                        s.big_bid = t + prm.big_pull_ms
            # a print through our price while our order stands alone in front of the recorded best:
            # in reality the taker would have hit us first
            bb, ba = s.best()
            o = s.bid
            if o is not None and o.ahead == o.ahead and o.left > 0 and (bb != bb or o.price > bb + 1e-9) and p <= o.price + 1e-9:
                f = _take(prints.get(tid, {}), p, t, o.left, 0)   # unused volume of this print only
                o.left -= f
                self.fill(s, tid, t, "yes", o.price, f, o.oid)
            o = s.ask
            if o is not None and o.ahead == o.ahead and o.left > 0 and (ba != ba or o.price < ba - 1e-9) and p >= o.price - 1e-9:
                f = _take(prints.get(tid, {}), p, t, o.left, 0)
                o.left -= f
                self.fill(s, tid, t, "no", o.price, f, o.oid)
            self.check_burst(self.ev_of[tid], t)
            return
        if k == 1:
            key = (t, rtv)
            if self.snap_key.get(tid) != key:
                s.bids.clear()
                s.asks.clear()
                self.snap_key[tid] = key
            (s.bids if side_v == 0 else s.asks)[px] = sz
        else:
            self.snap_key[tid] = None
            lv = s.bids if side_v == 0 else s.asks
            p, new = px, float(sz)
            before = lv.get(p, 0.0)
            if new > 0:
                lv[p] = new
            else:
                lv.pop(p, None)
            d = before - new
            o = s.bid if side_v == 0 else s.ask
            if d > 0 and o is not None and o.ahead == o.ahead and abs(o.price - p) < 1e-9:
                q = _consume(o, before, d, _take(prints.get(tid, {}), p, t, d, prm.trade_win_ms), prm.cancel_model)
                self.fill(s, tid, t, "yes" if side_v == 0 else "no", p, q, o.oid)
        bb, ba = s.best()
        if bb < ba:
            s.final_mid = (bb + ba) / 2
        self.check_burst(self.ev_of[tid], t)
        if t >= s.next_decide:
            self.decide(s, tid, t)
            s.next_decide = t + prm.decide_ms

    # ------------------------------------------------ results
    def result_row(self, tid: str) -> dict:
        s, prm, m = self.st[tid], self.prm, self.firsts[tid]
        mid = s.final_mid
        mark = s.yes * mid + s.no * (1 - mid) if mid == mid else 0.0
        liq = liquidation_value(s.yes, s.no, s.bids, s.asks)
        return {"token": tid, "question": m.get("question"), "type": m.get("sports_market_type"),
                "event": self.ev_of[tid], "notional": s.notional, "pairs": s.pairs, "left_yes": s.yes, "left_no": s.no,
                "cash": s.cash, "mark": mark, "pnl_mark": s.cash + mark,
                "rebate": s.notional * prm.rebate_bps / 1e4,
                "rate_per_day": self.rate_of[tid], "reward": s.rw, "reward_opt": s.rw_opt, "reward_pes": s.rw_pes,
                "minutes": s.minutes, "minutes_scored": s.minutes_scored, "final_mid": s.final_mid,
                "liq_value": liq,
                "capital": self.size_of[tid] * 1.0,
                **({f"reward_q{i}": s.rw_q[i] for i in range(4)} if QUARTER_REWARDS else {}),
                **({"hedge_n": s.hedge_n, "hedge_q": s.hedge_q, "hedge_fee": s.hedge_fee, "hedge_slip": s.hedge_slip}
                   if prm.hedge or prm.hedge_after_ms else {}),
                **({"entry": s.entry} if prm.scratch_c else {})}

    def results(self) -> pd.DataFrame:
        return pd.DataFrame([self.result_row(tid) for tid in self.st])

    def fills_frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.fills_log, columns=["token", "t", "side", "cost", "size", "mid_at_fill"])


def simulate(rec: dict, prm: Params, init: dict | None = None, tokens: set | None = None,
             reduce_only: set | None = None, on_intent=None, cash: float | None = None,
             cash_prio: dict | None = None, active_sched: list | None = None, entry: dict | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """init: first-token id -> (yes shares, no shares, mid) carried in from the previous window. The carried
    inventory is booked at that mid, so pnl_mark is the mark-to-market PnL of this window only.
    reduce_only: markets (first-token ids) that may only quote the side that pairs off their unpaired
    inventory, and nothing once they are flat (used for held markets the market filter has blocked).
    on_intent: optional callback for every order placement, cancel and fill (see MakerEngine)."""
    book, comp, meta = rec["book"], rec["comp"], rec["meta"]
    firsts = {m["tokens"][0]: m for m in meta.values() if m.get("tokens")}
    have = set(book["token_id"].dropna().unique()) & set(firsts)
    if tokens is not None:                     # quote only these markets (first-token ids)
        have &= set(tokens)
    prints = _prints(book, comp, have)
    ev = book[book["token_id"].isin(have) & (book["kind"] != 2)]
    # prints mapped onto the first token's price scale, as extra events (kind 2) in the same stream
    tr = book[book["kind"] == 2]
    on_first = tr["token_id"].isin(have)
    on_comp = tr["token_id"].map(comp).isin(have) & ~on_first
    pf = tr[on_first].copy()
    pc = tr[on_comp].copy()
    pc["token_id"] = pc["token_id"].map(comp)
    pc["price"] = 1 - pc["price"].astype(float)
    ev = pd.concat([ev, pf, pc]).sort_values(["ts_ms", "kind"], kind="stable")
    eng = MakerEngine(prm, {tid: firsts[tid] for tid in have}, prints=prints, init=init, reduce_only=reduce_only,
                      on_intent=on_intent, cash=cash, cash_prio=cash_prio, active_sched=active_sched, entry=entry)
    ts_a, tok_a = ev["ts_ms"].to_numpy(), ev["token_id"].to_numpy()
    kind_a, side_a = ev["kind"].to_numpy(), ev["side"].to_numpy()
    px_a = np.round(ev["price"].to_numpy().astype(float), 4)
    sz_a, rt_a = ev["size"].to_numpy(), ev["rt"].to_numpy()
    on_event = eng.on_event
    for i in range(len(ts_a)):
        on_event(tok_a[i], int(ts_a[i]), kind_a[i], side_a[i], px_a[i], sz_a[i], rt_a[i])
    res = eng.results()
    fl = eng.fills_frame()
    if not fl.empty:
        fl = _markouts(fl, book, have)
    return res, fl


def _markouts(fl: pd.DataFrame, book: pd.DataFrame, have: set) -> pd.DataFrame:
    """Mid of the first token 10 s and 60 s after each fill (from the server best bid/ask on deltas)."""
    d = book[book["token_id"].isin(set(fl.token)) & (book["kind"] == 0)][["token_id", "ts_ms", "best_bid", "best_ask"]]
    d = d[(d.best_bid > 0) & (d.best_ask > d.best_bid)]
    mids = {k: (g.ts_ms.to_numpy(), ((g.best_bid + g.best_ask) / 2).to_numpy()) for k, g in d.groupby("token_id")}
    for h in (10, 60):
        out = []
        for tok, t in zip(fl.token, fl.t):
            ts, m = mids.get(tok, (np.array([]), np.array([])))
            j = np.searchsorted(ts, t + h * 1000, side="right") - 1
            out.append(m[j] if 0 <= j < len(ts) and ts[j] > t else np.nan)
        fl[f"mid_{h}"] = out
        # value change per share of what we bought: YES rises with mid, NO falls
        fl[f"mo_{h}_c"] = np.where(fl.side == "yes", fl[f"mid_{h}"] - fl.cost, (1 - fl[f"mid_{h}"]) - fl.cost) * 100
    return fl


VARIANTS = [
    Params("rn1_clone"),
    Params("burst_guard", burst_n=3),
    Params("jump_guard", jump_c=2.0),
    Params("both_guards", burst_n=3, jump_c=2.0),
    Params("both_guards_skew", burst_n=3, jump_c=2.0, skew_ticks=1),
    Params("one_tick_back", ticks_back=1),
    Params("both_guards_1back", burst_n=3, jump_c=2.0, ticks_back=1),
    Params("pre_game_only", pre_game_only=True),
    Params("slow_1s_latency", latency_ms=1000),
    Params("combo", burst_n=3, skew_ticks=1, inv_cap=60),
    Params("combo_pre_game", burst_n=3, skew_ticks=1, inv_cap=60, pre_game_only=True),
]


def run(root: Path | str, variants=None, out: Path | str | None = None) -> pd.DataFrame:
    root = Path(root)
    rec = load(root)
    hours = (rec["book"]["rt"].max() - rec["book"]["rt"].min()) / 3600
    summ = []
    for prm in variants or VARIANTS:
        res, fl = simulate(rec, prm)
        n = len(fl)
        summ.append({
            "variant": prm.name, "fills": n, "notional": res.notional.sum(), "pairs": res.pairs.sum(),
            "pnl_mark": res.pnl_mark.sum(), "rebate_est": res.rebate.sum(),
            "net": res.pnl_mark.sum() + res.rebate.sum(),
            "left_usd": float((res.left_yes + res.left_no).sum()),
            "mo10_c": float((fl.mo_10_c * fl["size"]).sum() / fl["size"].sum()) if n else np.nan,
            "mo60_c": float((fl.mo_60_c * fl["size"]).sum() / fl["size"].sum()) if n else np.nan,
            "markets_traded": int((res.notional > 0).sum())})
        print(f"{prm.name}: {n} fills, notional ${res.notional.sum():,.0f}, net ${summ[-1]['net']:,.2f}", flush=True)
    df = pd.DataFrame(summ)
    out = Path(out) if out else REPORTS / f"MMSIM_{root.parent.name}.md"
    L = ["# Maker simulator: RN1-style quoting and improvements", "",
         f"- **Recording:** `{root}`, {hours:.2f} h, {rec['book']['token_id'].nunique()} tokens",
         f"- **Defaults:** {Params().size:g} shares per side, latency {Params().latency_ms} ms, one decision per market per second, inventory cap {Params().inv_cap:g} shares, maker rebate estimate {Params().rebate_bps:g} bps of notional.",
         "- **PnL marked at the final mid** (no resolutions yet). `net` = cash + inventory at mid + rebate estimate.",
         "- **Mark-outs** are cents per share, size-weighted, 10 s and 60 s after the fill. Negative means losses to informed traders.",
         "- **Method:** `rn1bot/mmsim.py` docstring.", "",
         "| Variant | Fills | Notional $ | Pairs | PnL at mid $ | Rebate est $ | Net $ | Net per hour $ | Mark-out 10 s | Mark-out 60 s | Markets |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in df.itertuples():
        L.append(f"| {r.variant} | {r.fills:,} | {r.notional:,.0f} | {r.pairs:,.0f} | {r.pnl_mark:,.2f} | {r.rebate_est:,.2f} | "
                 f"{r.net:,.2f} | {r.net / hours if hours else float('nan'):,.2f} | {r.mo10_c:+.2f} | {r.mo60_c:+.2f} | {r.markets_traded} |")
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"report {out}")
    return df


def validate(root: Path | str, prm: Params = Params()) -> dict:
    """Compare the simulator's fills with RN1's real fills in the same markets and hour."""
    from .bookfills import dedupe_fills
    rec = load(root)
    res, fl = simulate(rec, prm)
    rn = dedupe_fills(rec["fills"])
    comp = rec["comp"]
    firsts = {m["tokens"][0] for m in rec["meta"].values() if m.get("tokens")}
    rn["first"] = rn.token_id.map(lambda t: t if t in firsts else comp.get(t))
    t0, t1 = rec["book"]["rt"].min(), rec["book"]["rt"].max()
    rn = rn[(rn.timestamp >= t0) & (rn.timestamp <= t1) & rn["first"].isin(set(res.token))]
    a = fl.groupby("token").size() if not fl.empty else pd.Series(dtype=float)
    b = rn.groupby("first").size()
    j = pd.concat([a.rename("sim"), b.rename("rn1")], axis=1).fillna(0)
    both = j[(j.sim > 0) | (j.rn1 > 0)]
    return {"markets_sim_or_rn1": len(both), "markets_both": int(((both.sim > 0) & (both.rn1 > 0)).sum()),
            "rn1_markets_where_sim_also_filled_pct": float(((both.sim > 0) & (both.rn1 > 0)).sum() / max(1, (both.rn1 > 0).sum()) * 100),
            "corr_fill_counts": float(both.sim.corr(both.rn1)) if len(both) > 2 else np.nan,
            "sim_fills": int(len(fl)), "rn1_fills": int(len(rn))}


REWARD_VARIANTS = [
    Params("rw_best", size=100, rewards=True, rebate_bps=0, inv_cap=300),
    Params("rw_1back", size=100, ticks_back=1, rewards=True, rebate_bps=0, inv_cap=300),
    Params("rw_2back", size=100, ticks_back=2, rewards=True, rebate_bps=0, inv_cap=300),
    Params("rw_1back_jump", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000, rewards=True, rebate_bps=0, inv_cap=300),
    Params("rw_1back_skew_cap", size=100, ticks_back=1, skew_ticks=1, inv_cap=200, rewards=True, rebate_bps=0),
    Params("rw_1back_jump_news", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000, news_move_c=3.0,
           min_hours_to_end=48, rewards=True, rebate_bps=0, inv_cap=300),
    Params("rw_1back_jump_news_tight", size=100, ticks_back=1, jump_c=1.0, pull_ms=120000, news_move_c=2.0,
           news_cool_ms=3600000, min_hours_to_end=48, rewards=True, rebate_bps=0, inv_cap=300),
    Params("rw_best_jump_news", size=100, jump_c=1.0, pull_ms=120000, news_move_c=2.0, news_cool_ms=3600000,
           min_hours_to_end=48, rewards=True, rebate_bps=0, inv_cap=300),
]


def run_rewards(root: Path | str, variants=None, out: Path | str | None = None) -> pd.DataFrame:
    """Reward farming stage 2: rewards earned by our actual resting orders minus what the fills cost."""
    root = Path(root)
    rec = load(root)
    hours = (rec["book"]["rt"].max() - rec["book"]["rt"].min()) / 3600
    summ, per = [], {}
    for prm in variants or REWARD_VARIANTS:
        res, fl = simulate(rec, prm)
        res = res[res.rate_per_day > 0]
        per[prm.name] = res
        n = len(fl)
        fill_pnl = res.pnl_mark.sum()
        summ.append({"variant": prm.name, "markets": len(res), "fills": n, "notional": res.notional.sum(),
                     "reward": res.reward.sum(), "reward_opt": res.reward_opt.sum(), "reward_pes": res.reward_pes.sum(),
                     "fill_pnl": fill_pnl, "net": fill_pnl + res.reward.sum(), "net_pes": fill_pnl + res.reward_pes.sum(),
                     "left_shares": float((res.left_yes + res.left_no).sum()),
                     "mo60_c": float((fl.mo_60_c * fl["size"]).sum() / fl["size"].sum()) if n else np.nan,
                     "scored_pct": float(res.minutes_scored.sum() / max(1, res.minutes.sum()) * 100)})
        print(f"{prm.name}: reward ${res.reward.sum():.2f}, fills {n}, fill PnL ${fill_pnl:.2f}", flush=True)
    df = pd.DataFrame(summ)
    out = Path(out) if out else REPORTS / f"REWARDS2_{root.parent.name}.md"
    d = 24 / hours if hours else float("nan")
    L = ["# Reward farming stage 2: rewards minus the cost of fills", "",
         f"- **Recording:** `{root}`, {hours:.2f} h, {df.markets.max() if len(df) else 0} pooled markets.",
         "- **Quote:** 100 shares (or the market's min size, if larger) on both sides, re-placed every second. Same queue/fill model as `rn1bot/mmsim.py`.",
         "- **Reward:** our real resting orders are scored once a minute with the official formula, against everyone else in the book.",
         "- **Fill PnL:** cash spent plus inventory marked at the last mid. Pairs are merged at $1. Leftover inventory is marked, not held to resolution.",
         "- **Per-day columns** scale this window to 24 h. That is only valid if the window is typical.", "",
         "| Variant | Fills | Notional $ | Reward $ (pes / opt) | Fill PnL $ | Net $ | Net per day $ | Net per day, pessimistic $ | Mark-out 60 s (c) | Minutes scored % | Leftover shares |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in df.itertuples():
        L.append(f"| {r.variant} | {r.fills:,} | {r.notional:,.0f} | {r.reward:,.2f} ({r.reward_pes:,.2f} / {r.reward_opt:,.2f}) | "
                 f"{r.fill_pnl:,.2f} | {r.net:,.2f} | {r.net * d:,.0f} | {r.net_pes * d:,.0f} | {r.mo60_c:+.2f} | {r.scored_pct:.0f} | {r.left_shares:,.0f} |")
    best = df.sort_values("net", ascending=False).iloc[0].variant if len(df) else None
    if best:
        b = per[best].assign(net=lambda x: x.reward + x.pnl_mark).sort_values("net", ascending=False)
        L += ["", f"## Markets, best variant ({best})", "",
              "| Market | Pool $/day | Reward $ | Fill PnL $ | Net $ | Fills notional $ | Leftover shares |", "|---|---|---|---|---|---|---|"]
        for r in pd.concat([b.head(12), b.tail(8)]).itertuples():
            L.append(f"| {str(r.question)[:70]} | {r.rate_per_day:,.0f} | {r.reward:,.2f} | {r.pnl_mark:,.2f} | {r.net:,.2f} | {r.notional:,.0f} | {r.left_yes + r.left_no:,.0f} |")
        per[best].to_parquet(out.with_suffix(".parquet"))
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"report {out}")
    return df


def calibrate(root: Path | str, out: Path | str | None = None) -> pd.DataFrame:
    """Check the queue/fill model against RN1's real fills in the same recording.

    For the markets where RN1 filled, compares taker volume captured: shares filled / print volume
    (both tokens, mapped onto the first token). RN1 rests bigger orders than our 20 shares, so its
    capture is an upper reference, not a target to hit exactly. Also counts fill events per market-hour."""
    from .bookfills import dedupe_fills
    root = Path(root)
    rec = load(root)
    book, comp = rec["book"], rec["comp"]
    firsts = {m["tokens"][0] for m in rec["meta"].values() if m.get("tokens")}
    t0, t1 = book["rt"].min(), book["rt"].max()
    hours = (t1 - t0) / 3600
    rn = dedupe_fills(rec["fills"])
    rn = rn[(rn.timestamp >= t0) & (rn.timestamp <= t1)].copy()
    rn["first"] = rn.token_id.map(lambda x: x if x in firsts else comp.get(x))
    rn = rn[rn["first"].isin(set(book.token_id.unique()))]
    rn_markets = set(rn["first"])
    tr = book[book.kind == 2].copy()
    tr["first"] = tr.token_id.map(lambda x: x if x in firsts else comp.get(x))
    vol = tr[tr["first"].isin(rn_markets)].groupby("first")["size"].sum()
    both = tr.groupby("first").token_id.nunique()
    rows = [{"model": "RN1 (real)", "fills": len(rn), "shares": rn["size"].sum(), "usd": (rn["size"] * rn.price).sum()}]
    for name, prm in [("sim, prorata cancels (default)", Params()), ("sim, cancels behind us (pessimistic)", Params(cancel_model="back")),
                      ("sim, 500 ms trade window", Params(trade_win_ms=500))]:
        _, fl = simulate(rec, prm)
        f = fl[fl.token.isin(rn_markets)]
        rows.append({"model": name, "fills": len(f), "shares": f["size"].sum(), "usd": (f["size"] * f.cost).sum(),
                     "fills_all_markets": len(fl), "usd_all_markets": (fl["size"] * fl.cost).sum()})
        print(name, len(fl), flush=True)
    df = pd.DataFrame(rows)
    df["capture_pct"] = df.shares / vol.sum() * 100
    df["fills_per_market_hour"] = df.fills / max(1, len(rn_markets)) / hours
    out = Path(out) if out else REPORTS / f"MMSIM_CALIBRATION_{root.parent.name}.md"
    L = ["# Queue-model calibration against RN1's real fills", "",
         f"- **Recording:** `{root}`, {hours:.2f} h. RN1 filled in {len(rn_markets)} of the recorded markets.",
         f"- **Print volume in those markets** (both tokens): {vol.sum():,.0f} shares. Tokens with prints on both sides of the pair: {(both == 2).mean() * 100:.0f}%.",
         "- **Capture** = shares filled / print volume in RN1's markets. RN1 rests far more than 20 shares, so its capture is a ceiling for our 20-share bot.", "",
         "| Model | Fills (RN1 markets) | Shares | $ | Capture % | Fills per market-hour | Fills, all markets | $, all markets |",
         "|---|---|---|---|---|---|---|---|"]
    for r in df.itertuples():
        L.append(f"| {r.model} | {r.fills:,} | {r.shares:,.0f} | {r.usd:,.0f} | {r.capture_pct:.2f} | {r.fills_per_market_hour:.1f} | "
                 f"{'' if r.fills_all_markets != r.fills_all_markets else f'{r.fills_all_markets:,.0f}'} | "
                 f"{'' if r.usd_all_markets != r.usd_all_markets else f'{r.usd_all_markets:,.0f}'} |")
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"report {out}")
    return df
