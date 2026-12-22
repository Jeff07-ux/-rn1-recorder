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
from collections import defaultdict
import os
import re
from pathlib import Path

import numpy as np
import pandas as pd

from .bookfills import GH_DIR, fetch, load, load_meta
from .mmsim import Params, cluster_key, simulate
from .paths import STATE

PAPER_DIR = Path(os.getenv("PAPER_DIR", STATE / "paper"))
REC_DIR = Path(os.getenv("PAPER_REC_DIR", GH_DIR / "rewards"))

# The strategy under test, frozen before the forward test started (2026-12-17): 100 shares (or the
# market's min size) on both sides, one tick behind the best, quotes pulled for 60 s after a 2c mid jump.
PAPER_PARAMS = Params("paper_rw_1back_jump", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                      rewards=True, rebate_bps=0, inv_cap=300)

BANKROLL = float(os.getenv("PAPER_BANKROLL", "5000"))
GUARD_USD = 0.2 * BANKROLL     # inventory guard: on above 20% of the bankroll, off below 10%

# Research variants, picked with PAPER_VARIANT (default: the frozen strategy above). Use a separate PAPER_DIR.
VARIANTS = {
    "base": PAPER_PARAMS,
    "exit1": Params("paper_rw_1back_jump_exit1", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                    rewards=True, rebate_bps=0, inv_cap=300, exit_ticks=1),
    "exit1_cap150": Params("paper_rw_1back_jump_exit1_cap150", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                           rewards=True, rebate_bps=0, inv_cap=150, exit_ticks=1),
    "exit_guard": Params("paper_rw_1back_jump_exitguard", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                         rewards=True, rebate_bps=0, inv_cap=300, exit_ticks=1, guard_usd=GUARD_USD),
    "stop_add": Params("paper_rw_1back_jump_stopadd", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                       rewards=True, rebate_bps=0, inv_cap=300, stop_add=True, guard_usd=GUARD_USD),
    # small bankroll: the market's minimum size (at least 5 shares), the base strategy otherwise
    "small": Params("paper_rw_1back_jump_small", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                    rewards=True, rebate_bps=0, inv_cap=300),
    "small_exit_guard": Params("paper_rw_1back_jump_small_exitguard", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                               rewards=True, rebate_bps=0, inv_cap=300, exit_ticks=1, guard_usd=GUARD_USD),
    # small bankroll, version 2 (2026-12-18): hard account inventory cap and a market choice that never
    # quotes more than the bankroll. Above SMALL_V2_INV_USD of inventory (at mid) the bot stops adding to any
    # market's unpaired side and quotes the pairing side one tick closer; per market at most 40 unpaired shares.
    "small_v2": Params("paper_rw_1back_jump_small_v2", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                       rewards=True, rebate_bps=0, inv_cap=40, exit_ticks=1, stop_add=True,
                       guard_usd=0.5 * BANKROLL),
    # version 3: small_v2's market choice and 40-share cap, but no stop_add (it cancelled reward-earning
    # quotes): above the $ guard only the pairing side moves one tick closer.
    "small_v3": Params("paper_rw_1back_jump_small_v3", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                       rewards=True, rebate_bps=0, inv_cap=40, exit_ticks=1, guard_usd=0.5 * BANKROLL),
    # ablations of v2 (2026-12-18): only the 40-share cap, or only the budget fix (held markets charged, min <= 50)
    "small_cap40": Params("paper_rw_1back_jump_small_cap40", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                          rewards=True, rebate_bps=0, inv_cap=40, exit_ticks=1, guard_usd=GUARD_USD),
    # event risk (2026-12-18): the base strategy, but an event whose unpaired inventory is above $300 stops
    # adding to it; the _end variants also stop quoting markets that end within 24 / 48 hours
    "ev_cap300": Params("paper_rw_1back_jump_evcap300", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                        rewards=True, rebate_bps=0, inv_cap=300, event_cap_usd=300.0),
    "ev_cap300_end24": Params("paper_rw_1back_jump_evcap300_end24", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                              rewards=True, rebate_bps=0, inv_cap=300, event_cap_usd=300.0, min_hours_to_end=24.0),
    "ev_cap300_end48": Params("paper_rw_1back_jump_evcap300_end48", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                              rewards=True, rebate_bps=0, inv_cap=300, event_cap_usd=300.0, min_hours_to_end=48.0),
    # cluster cap: ev_cap300 plus at most $400 of unpaired inventory per subject (mmsim.cluster_key)
    "ev_cap300_cl400": Params("paper_rw_1back_jump_evcap300_cl400", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                              rewards=True, rebate_bps=0, inv_cap=300, event_cap_usd=300.0, cluster_cap_usd=400.0),
    # the frozen strategy with only the "_safe" market choice (no event or cluster cap), to isolate its effect
    "base_safe": Params("paper_rw_1back_jump_safe", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                        rewards=True, rebate_bps=0, inv_cap=300),
    # base_safe plus: markets on a scheduled data release stop quoting 24 hours before the release (end date)
    "base_safe_rel24": Params("paper_rw_1back_jump_rel24_safe", size=100, ticks_back=1, jump_c=2.0, pull_ms=60000,
                              rewards=True, rebate_bps=0, inv_cap=300, release_cutoff_h=24.0),
    # the cluster-capped strategy plus the "_safe" market choice (no live-data markets, losers dropped)
    "ev_cap300_cl400_safe": Params("paper_rw_1back_jump_evcap300_cl400_safe", size=100, ticks_back=1, jump_c=2.0,
                                   pull_ms=60000, rewards=True, rebate_bps=0, inv_cap=300, event_cap_usd=300.0,
                                   cluster_cap_usd=400.0),
    # paper_safe at each market's minimum size (size 5 = max(5, min)) so a small bankroll spreads over more markets
    "safe_min": Params("paper_rw_1back_jump_min_safe", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                       rewards=True, rebate_bps=0, inv_cap=300, event_cap_usd=300.0, cluster_cap_usd=400.0),
    "small_budget_v2": Params("paper_rw_1back_jump_small_budget_v2", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                              rewards=True, rebate_bps=0, inv_cap=300, exit_ticks=1, guard_usd=GUARD_USD),
    "small_stop_add": Params("paper_rw_1back_jump_small_stopadd", size=5, ticks_back=1, jump_c=2.0, pull_ms=60000,
                             rewards=True, rebate_bps=0, inv_cap=300, stop_add=True, guard_usd=GUARD_USD),
}
# Market choice for the small variants: skip markets whose reward minimum is above this many shares,
# and put at most this share of the bankroll into one event.
SMALL_MAX_MIN_SIZE = 100.0
SMALL_EVENT_CAP = 0.25
# small_v2 only: skip markets whose reward minimum is above this many shares, and charge markets that
# still hold inventory (they keep quoting) against the budget before choosing new ones.
SMALL_V2_MAX_MIN_SIZE = 50.0
PAPER_PARAMS = VARIANTS[os.getenv("PAPER_VARIANT", "base")]
# The event and cluster caps were sized for a $5k bankroll ($300 / $400). A small account never reaches them,
# so they scale down: at most CAP_SHARE of the bankroll per event and per cluster (no change at $5k).
CAP_SHARE = 0.25
if PAPER_PARAMS.event_cap_usd or PAPER_PARAMS.cluster_cap_usd:
    import dataclasses
    PAPER_PARAMS = dataclasses.replace(
        PAPER_PARAMS,
        event_cap_usd=min(PAPER_PARAMS.event_cap_usd, CAP_SHARE * BANKROLL) if PAPER_PARAMS.event_cap_usd else 0.0,
        cluster_cap_usd=min(PAPER_PARAMS.cluster_cap_usd, CAP_SHARE * BANKROLL) if PAPER_PARAMS.cluster_cap_usd else 0.0)
# test override: PAPER_SIZE sets the order size (shares) and keeps inv_cap at 3 orders
if os.getenv("PAPER_SIZE"):
    import dataclasses
    _sz = float(os.getenv("PAPER_SIZE"))
    PAPER_PARAMS = dataclasses.replace(PAPER_PARAMS, size=_sz, inv_cap=3 * _sz)
# test override: PAPER_SKEW sets skew_ticks (the heavy side quotes this many ticks further back)
if os.getenv("PAPER_SKEW"):
    import dataclasses
    PAPER_PARAMS = dataclasses.replace(PAPER_PARAMS, skew_ticks=int(os.getenv("PAPER_SKEW")))
# test overrides: PAPER_TICKS_BACK, PAPER_JUMP_C (cents), PAPER_PULL_MS, PAPER_EXIT_TICKS (the side that pairs
# off unpaired inventory quotes this many ticks closer, always on: no guard)
for _env, _fld, _cast in (("PAPER_TICKS_BACK", "ticks_back", int), ("PAPER_JUMP_C", "jump_c", float),
                          ("PAPER_PULL_MS", "pull_ms", int), ("PAPER_EXIT_TICKS", "exit_ticks", int),
                          ("PAPER_LATENCY_MS", "latency_ms", int)):   # delay sweep (2026-12-20)
    if os.getenv(_env):
        import dataclasses
        PAPER_PARAMS = dataclasses.replace(PAPER_PARAMS, **{_fld: _cast(os.getenv(_env))})
# test overrides (2026-12-19): PAPER_REDUCE_END_H (reduce-only this many hours before the end),
# PAPER_MID_BAND (reduce-only while the mid is outside [band, 1 - band])
for _env, _fld in (("PAPER_REDUCE_END_H", "reduce_end_h"), ("PAPER_MID_BAND", "mid_band"),
                   ("PAPER_MIN_DEPTH", "min_depth_mult")):
    if os.getenv(_env):
        import dataclasses
        PAPER_PARAMS = dataclasses.replace(PAPER_PARAMS, **{_fld: float(os.getenv(_env))})
# test overrides (2026-12-19): PAPER_MAX_SPREAD (ticks), PAPER_DEPTH_TICKS; PAPER_MIN_DEPTH is in the loop above
for _env, _fld in (("PAPER_MAX_SPREAD", "max_spread_ticks"), ("PAPER_DEPTH_TICKS", "depth_ticks")):
    if os.getenv(_env):
        import dataclasses
        PAPER_PARAMS = dataclasses.replace(PAPER_PARAMS, **{_fld: int(os.getenv(_env))})
# research override (2026-12-20): PAPER_SET="field=value;field=value" sets any Params field (typed from its default)
if os.getenv("PAPER_SET"):
    import dataclasses
    _kw = {}
    for _kv in os.getenv("PAPER_SET").split(";"):
        if _kv.strip():
            _k, _v = _kv.split("=", 1)
            _t = type(getattr(PAPER_PARAMS, _k.strip()))
            _kw[_k.strip()] = (_v.strip().lower() in ("1", "true")) if _t is bool else _t(_v)
    PAPER_PARAMS = dataclasses.replace(PAPER_PARAMS, **_kw)
# research override (2026-12-21, instant-hedge test): PAPER_FEE_FILE = json {first token: taker fee rate} for
# Params.hedge (mmsim.FEE_RATE); markets missing from it pay hedge_fee_default
if os.getenv("PAPER_FEE_FILE"):
    from . import mmsim as _mm
    _mm.FEE_RATE.update(json.loads(Path(os.getenv("PAPER_FEE_FILE")).read_text()))
# research override (2026-12-20): PAPER_MO_SKIP="c,shares" also skips (and makes reduce-only) a market whose fills so
# far average a 60 s mark-out below -c cents over at least `shares` shares (file markouts.csv of the account)
MO_SKIP = tuple(float(x) for x in os.getenv("PAPER_MO_SKIP").split(",")) if os.getenv("PAPER_MO_SKIP") else None
# research override (2026-12-20): PAPER_EXIT_UNREC_H=N sells a held position at its last liquidation value once its
# market has been missing from the recording for N hours in a row (it left the reward pools, so the recorder dropped
# it: without this the position stays frozen at its last mid and blocks the budget)
EXIT_UNREC_H = int(os.getenv("PAPER_EXIT_UNREC_H") or 0)
# research override (2026-12-21): PAPER_EXIT_FEE=1 charges those exits the taker fee (rate x p x (1 - p) per share,
# rate from PAPER_FEE_FILE); before this, exits were booked fee-free
EXIT_FEE = os.getenv("PAPER_EXIT_FEE") == "1"
# research override (2026-12-20, "stop before the answer comes out"): PAPER_END_CUT_H=N pulls every quote of a market
# from N hours before its end date on (Params.min_hours_to_end), and the bankroll account's market choice skips the
# markets that reach that point during the hour, so their budget goes to other markets. The end date is in the
# recorded metadata, known in advance. Small N (0.01) = stop at the end date only.
END_CUT_H = float(os.getenv("PAPER_END_CUT_H") or 0)
# research override (2026-12-21, prefer long-dated markets): PAPER_MIN_DAYS=N skips, in the market choice of a "_safe"
# account, every market whose end date is less than N days away; held ones go pair-off only (_safe_blocked). Unlike
# PAPER_END_CUT_H it does not pull the quotes that pair off held inventory.
MIN_DAYS = float(os.getenv("PAPER_MIN_DAYS") or 0)
if END_CUT_H:
    import dataclasses
    PAPER_PARAMS = dataclasses.replace(PAPER_PARAMS, min_hours_to_end=END_CUT_H)


# research overrides (2026-12-20, weather test): PAPER_ONLY_RE=regex restricts the bankroll account's market choice
# to markets whose question matches; PAPER_PULL_FILE=json {first-token id: [[start_ms, end_ms], ...]} pulls every
# quote of those markets during the windows (mmsim.PULL_WIN).
ONLY_RE = re.compile(os.getenv("PAPER_ONLY_RE"), re.I) if os.getenv("PAPER_ONLY_RE") else None
if os.getenv("PAPER_PULL_FILE"):
    from . import mmsim as _mm
    for _t, _w in json.loads(Path(os.getenv("PAPER_PULL_FILE")).read_text()).items():
        _w = sorted(_w)
        _m = []                                       # merge overlapping windows
        for _s, _e in _w:
            if _m and _s <= _m[-1][1]:
                _m[-1][1] = max(_m[-1][1], _e)
            else:
                _m.append([_s, _e])
        _mm.PULL_WIN[str(_t)] = (np.array([a for a, _ in _m], dtype=np.int64), np.array([b for _, b in _m], dtype=np.int64))


def _merged(w: list) -> tuple:
    m = []
    for s_, e_ in sorted(w):
        if m and s_ <= m[-1][1]:
            m[-1][1] = max(m[-1][1], e_)
        else:
            m.append([s_, e_])
    return np.array([a for a, _ in m], dtype=np.int64), np.array([b for _, b in m], dtype=np.int64)


# research override (2026-12-20, informed wallets, forward test): PAPER_WALLET_PULL="delay_s,hold_s" turns the side
# an informed wallet's trade points against pair-only (rn1bot/wallets.py). Labels are rebuilt for every hour from the
# public tape of the 7 days before it, so nothing after the hour is used. The tape is fetched once per run (Data API,
# no key) and cached in the recording folder for the next account of the same job; PAPER_WALLET_TAPE=parquet reads a
# saved tape instead (local replays).
WALLET_PULL = tuple(int(x) for x in os.getenv("PAPER_WALLET_PULL").split(",")) if os.getenv("PAPER_WALLET_PULL") else None
_WT: dict = {"tape": None, "start": 0, "end": 0, "cids": set()}


# research override (2026-12-20, fill toxicity): PAPER_TOX="max_c,min_n" leaves out of the market choice every market
# whose takers won more than max_c cents per $ (30-minute mark-out) over the 7 days before the hour, counting markets
# with min_n or more such trades (rn1bot/wallets.toxicity). Same tape as PAPER_WALLET_PULL.
TOX = tuple(float(x) for x in os.getenv("PAPER_TOX").split(",")) if os.getenv("PAPER_TOX") else None
# cash limit (2026-12-21): PAPER_CASH_LIMIT=1 makes a bankroll account's resting buys fit in its cash (bankroll minus
# the inventory it holds at the hour's start), as the exchange enforces; without it the replay can rest more bids than
# the bankroll (about $700 at $500). See mmsim.MakerEngine (cash).
CASH_LIMIT = os.getenv("PAPER_CASH_LIMIT", "0") not in ("", "0")
# PAPER_CASH_USD=x (2026-12-21): with the cash limit, the cash is x instead of the bankroll; the market choice, guards
# and caps still follow the bankroll. Measures how much cash a bankroll's quoting really needs.
CASH_USD = float(os.getenv("PAPER_CASH_USD") or 0) or None
# wide-spread filter (2026-12-21, after arXiv 2606.04217: wide-spread niche markets draw informed specialists):
# PAPER_MAX_SPREAD_C=x leaves out of the market choice every market whose spread at the hour's start (recorder
# markets file, Gamma's spread) is above x cents.
MAX_SPREAD_C = float(os.getenv("PAPER_MAX_SPREAD_C")) if os.getenv("PAPER_MAX_SPREAD_C") else None
TOX_SKIP: set = set()
# farmer-study overrides (2026-12-22, research): PAPER_SKIP_FILE = json list of first tokens that are never picked (held
# ones only pair off, like the "_safe" skips); PAPER_BOOST_FILE = json {hour key: {first token: factor}} multiplies the
# ranking's reward per $ in the market choice of that hour. Built by data/state/fills_1220/ideas/sweep_edge.py.
SKIP_TOKENS = set(json.loads(Path(os.getenv("PAPER_SKIP_FILE")).read_text())) if os.getenv("PAPER_SKIP_FILE") else set()
# PAPER_ONLY_FILE = json {hour key: [first tokens]}: only these markets are picked in that hour; a held market that is not in
# the list only pairs off (near-0/1 account: the list holds the markets whose mid is near 0 or 1 before the hour).
ONLY_TOKENS = {k: set(v) for k, v in json.loads(Path(os.getenv("PAPER_ONLY_FILE")).read_text()).items()} \
    if os.getenv("PAPER_ONLY_FILE") else None
BOOST = json.loads(Path(os.getenv("PAPER_BOOST_FILE")).read_text()) if os.getenv("PAPER_BOOST_FILE") else {}

# PAPER_THEME_CAP=x (2026-12-22): the markets picked or held on one theme get at most x of the bankroll in quotes. Theme =
# mmsim.cluster_key of the event, with all GPU rental-price events as one theme.
THEME_CAP = float(os.getenv("PAPER_THEME_CAP") or 0)
GPU_RE = re.compile(r"\b[habg]b?\d{3}\b|gpu|ornn", re.I)


def _theme(m: dict) -> str:
    from .mmsim import cluster_key
    return "gpu" if GPU_RE.search(f"{m.get('question')} {m.get('event_slug')}") else cluster_key(m.get("event_slug") or "")


def _boosted(rank: dict, key: str) -> dict:
    b = BOOST.get(key)
    return {t: {**v, "y": v["y"] * b.get(t, 1.0)} for t, v in rank.items()} if b else rank


def _hour_ts(key: str) -> int:
    return int(pd.Timestamp(f"{key[:4]}-{key[4:6]}-{key[6:8]} {key[9:11]}:00", tz="UTC").timestamp())


def _tox_hour(key: str, meta: dict) -> None:
    from . import wallets as _w
    h0 = _hour_ts(key)
    first_of = {m["condition_id"]: str(m["tokens"][0]) for m in meta.values() if m.get("tokens")}
    tape = _tape(h0, h0 + 3600, first_of)
    tox = _w.toxicity(tape, h0, min_n=int(TOX[1]))
    bad = set(tox.index[tox > TOX[0]])
    TOX_SKIP.clear()
    TOX_SKIP.update(str(x) for m in meta.values() if m.get("condition_id") in bad for x in m.get("tokens") or ())
    print(f"paper[tox] {key}: {len(tox)} markets scored, {len(bad)} left out", flush=True)


def _wallet_hour(key: str, meta: dict) -> None:
    from . import mmsim as _mm
    from . import wallets as _w
    h0 = _hour_ts(key)
    h1 = h0 + 3600
    first_of = {m["condition_id"]: str(m["tokens"][0]) for m in meta.values() if m.get("tokens")}
    tape = _tape(h0, h1, first_of)
    wallets = _w.informed(tape, h0)
    bid, ask = _w.side_windows(tape, wallets, first_of, h0, h1, delay=WALLET_PULL[0], hold=WALLET_PULL[1])
    _mm.PULL_BID.clear()
    _mm.PULL_BID.update(bid)
    _mm.PULL_ASK.clear()
    _mm.PULL_ASK.update(ask)
    print(f"paper[wallets] {key}: {len(wallets)} informed wallets, {len(bid)} bid / {len(ask)} ask markets pulled",
          flush=True)


def _tape(h0: int, h1: int, first_of: dict) -> pd.DataFrame:
    """Public taker tape covering the 7 days before h0 up to h1, for these markets (see PAPER_WALLET_PULL)."""
    import time as _time
    from . import wallets as _w
    if _WT["tape"] is None and os.getenv("PAPER_WALLET_TAPE"):
        _WT.update(tape=_w.prepare(pd.read_parquet(os.getenv("PAPER_WALLET_TAPE"))), start=0, end=2 ** 62,
                   cids=None)
    if _WT["cids"] is not None:                       # live tape: fetch what this hour needs and is not loaded yet
        cache, info = REC_DIR / "wallet_tape.parquet", REC_DIR / "wallet_tape.json"
        if _WT["tape"] is None and cache.exists() and info.exists():
            i = json.loads(info.read_text())
            if i["start"] <= h0 - _w.LABEL_DAYS * 86400 and i["end"] >= h1:
                _WT.update(tape=pd.read_parquet(cache), start=i["start"], end=i["end"], cids=set(i["cids"]))
        if _WT["tape"] is None or _WT["start"] > h0 - _w.LABEL_DAYS * 86400 or _WT["end"] < h1:
            start, end = h0 - _w.LABEL_DAYS * 86400, int(_time.time())
            _WT.update(tape=_w.fetch_tape(first_of, start, end), start=start, end=end, cids=set(first_of))
        missing = set(first_of) - _WT["cids"]
        if missing:
            _WT["tape"] = _w.prepare(pd.concat([_WT["tape"], _w.fetch_tape(missing, _WT["start"], _WT["end"])],
                                               ignore_index=True)) if len(_WT["tape"]) else \
                _w.fetch_tape(missing, _WT["start"], _WT["end"])
            _WT["cids"] |= missing
        _WT["tape"].to_parquet(cache)
        info.write_text(json.dumps({"start": _WT["start"], "end": _WT["end"], "cids": sorted(_WT["cids"])}))
    return _WT["tape"]


# research override (2026-12-21, event fair price): PAPER_LEAN_FILE=json {first-token id: {"bid": [[start_ms, end_ms],
# ...], "ask": [...]}} puts that side 1 tick further back during the windows (mmsim.LEAN_BID / LEAN_ASK), unless it
# pairs off inventory. Built by data/state/fills_1220/ideas/basket_lean.py.
if os.getenv("PAPER_LEAN_FILE"):
    from . import mmsim as _mm
    for _t, _d in json.loads(Path(os.getenv("PAPER_LEAN_FILE")).read_text()).items():
        if _d.get("bid"):
            _mm.LEAN_BID[str(_t)] = _merged(_d["bid"])
        if _d.get("ask"):
            _mm.LEAN_ASK[str(_t)] = _merged(_d["ask"])


# research override (2026-12-20, informed wallets): PAPER_PULL_SIDE_FILE=json {first-token id: {"bid": [[start_ms,
# end_ms], ...], "ask": [...]}} makes that side pair-only during the windows (mmsim.PULL_BID / PULL_ASK)
if os.getenv("PAPER_PULL_SIDE_FILE"):
    from . import mmsim as _mm
    for _t, _d in json.loads(Path(os.getenv("PAPER_PULL_SIDE_FILE")).read_text()).items():
        if _d.get("bid"):
            _mm.PULL_BID[str(_t)] = _merged(_d["bid"])
        if _d.get("ask"):
            _mm.PULL_ASK[str(_t)] = _merged(_d["ask"])


def _near_end(meta: dict, key: str, cut_h: float) -> set:
    """Tokens whose end date is less than cut_h hours after the end of hour key (YYYYMMDD/HH), or already past."""
    hour_end = pd.Timestamp(f"{key[:4]}-{key[4:6]}-{key[6:8]} {key[9:11]}:00", tz="UTC") + pd.Timedelta(hours=1)
    out = set()
    for t, m in meta.items():
        e = pd.to_datetime(m.get("end_date"), utc=True, errors="coerce")
        if e is not pd.NaT and e == e and (e - hour_end).total_seconds() < cut_h * 3600:
            out.add(t)
    return out


def _exit_unrecorded(rec: dict, state: dict) -> tuple[float, int]:
    """PAPER_EXIT_UNREC_H: (PnL against the mark, positions closed) of held markets missing from this hour."""
    present = set(rec["book"]["token_id"].dropna().unique())
    unrec, liq = state.setdefault("unrec", {}), state.setdefault("liq", {})
    pnl, n = 0.0, 0
    for t in list(state["pos"]):
        if t in present:
            unrec.pop(t, None)
            continue
        unrec[t] = unrec.get(t, 0) + 1
        if unrec[t] >= EXIT_UNREC_H:
            y, no, m = state["pos"].pop(t)
            mark = y * m + no * (1 - m) if m == m else 0.0
            pnl += liq.pop(t, mark) - mark
            if EXIT_FEE and m == m:       # the exit sells into the book: a taker trade that pays the market's fee
                from .mmsim import FEE_RATE
                r = FEE_RATE.get(t, PAPER_PARAMS.hedge_fee_default)
                pnl -= r * m * (1 - m) * abs(y - no)
            unrec.pop(t)
            n += 1
    return pnl, n
# test override: PAPER_EVENT_CAP / PAPER_CLUSTER_CAP set the caps in $ directly
if os.getenv("PAPER_EVENT_CAP") or os.getenv("PAPER_CLUSTER_CAP"):
    import dataclasses
    PAPER_PARAMS = dataclasses.replace(
        PAPER_PARAMS, event_cap_usd=float(os.getenv("PAPER_EVENT_CAP") or PAPER_PARAMS.event_cap_usd),
        cluster_cap_usd=float(os.getenv("PAPER_CLUSTER_CAP") or PAPER_PARAMS.cluster_cap_usd))


def _hours(rec_dir: Path) -> list[tuple[str, Path, str]]:
    """(sort key, run dir, 'YYYYMMDD/HH') for every recorded hour, oldest first."""
    out = []
    for run in sorted(p for p in rec_dir.glob("*") if p.is_dir()):
        root = run / "recorder"
        keys = {f"{f.parent.name}/{f.name[:2]}" for f in root.glob("*/*_book_*.parquet")
                if re.match(r"\d{8}$", f.parent.name)}
        out += [(k.replace("/", "") + run.name, root, k) for k in keys]
    return sorted(out)


BANK_DIR = PAPER_DIR / f"bankroll_{BANKROLL / 1000:g}k"


def _load_state(d: Path = PAPER_DIR) -> dict:
    f = d / "state.json"
    return json.loads(f.read_text()) if f.exists() else {"done": [], "pos": {}, "started": None}


def _inv_usd(state: dict) -> float:
    return float(sum(y * m + n * (1 - m) for y, n, m in state["pos"].values() if m == m))


def _inv_liq(state: dict) -> float:
    """Open inventory at liquidation value (mmsim.liquidation_value); a market without a book value yet counts
    at mid."""
    liq = state.get("liq", {})
    return float(sum(liq.get(t, y * m + n * (1 - m) if m == m else 0.0) for t, (y, n, m) in state["pos"].items()))


def step(rec: dict, root: Path, key: str, state: dict, d: Path = PAPER_DIR, tokens: set | None = None,
         reduce_only: set | None = None, cash: float | None = None, cash_prio: dict | None = None,
         active_sched: list | None = None):
    """Replay one hour for one account, update its inventory in state; returns (ledger row, per-market result).
    reduce_only: held markets that may only pair off their inventory (blocked by the "_safe" filter)."""
    ex_pnl, ex_n = _exit_unrecorded(rec, state) if EXIT_UNREC_H else (0.0, 0)
    init = {t: tuple(v) for t, v in state["pos"].items()}
    res, fl = simulate(rec, PAPER_PARAMS, init=init, tokens=None if tokens is None else set(tokens) | set(init),
                       reduce_only=reduce_only, cash=cash, cash_prio=cash_prio, active_sched=active_sched,
                       **({"entry": state.get("entry", {})} if PAPER_PARAMS.scratch_c else {}))
    if not res.empty:
        res = res[(res.rate_per_day > 0) | res.token.isin(set(init))]
    if res.empty:                  # an hour with no quotable market (e.g. a few minutes at a recorder restart)
        if not ex_n:
            return None, res
        inv = _inv_usd(state)      # only exits this hour: book them
        return ({"hour": key, "run": root.parent.name, "hours_covered": 1.0, "markets": 0, "fills": 0, "notional": 0.0,
                 "reward": 0.0, "reward_pes": 0.0, "reward_opt": 0.0, "fill_pnl": round(ex_pnl, 4), "net": round(ex_pnl, 4),
                 "net_pes": round(ex_pnl, 4), "mo60_c": np.nan, "inventory_usd": round(inv, 2),
                 "inventory_liq": round(_inv_liq(state), 2), "open_positions": len(state["pos"]), "capital_bids": 0.0,
                 "exits": ex_n, "exit_pnl": round(ex_pnl, 4)}, res)
    if PAPER_PARAMS.scratch_c:     # average price of the unpaired shares, carried to the next hour
        ent = state.setdefault("entry", {})
        for t, e in zip(res.token, res.entry):
            if e == e:
                ent[t] = float(e)
            else:
                ent.pop(t, None)
    liq = state.setdefault("liq", {})      # token -> liquidation value at the last hour it was replayed
    for r in res.itertuples():
        if r.left_yes > 1e-9 or r.left_no > 1e-9:
            state["pos"][r.token] = [r.left_yes, r.left_no, r.final_mid]
            liq[r.token] = r.liq_value
        else:
            state["pos"].pop(r.token, None)
            liq.pop(r.token, None)
    span = rec.get("rt_span")      # set when only some tokens were read: the span of the whole hour
    hours = (span[1] - span[0]) / 3600 if span else (rec["book"]["rt"].max() - rec["book"]["rt"].min()) / 3600
    inv_usd = _inv_usd(state)
    det = res.assign(hour=key, net=res.reward + res.pnl_mark)[
        ["hour", "token", "question", "rate_per_day", "reward", "pnl_mark", "net", "notional", "left_yes", "left_no"]]
    det = det[(det.reward > 0) | (det.notional > 0) | (det.left_yes + det.left_no > 0)]
    f = d / "markets.csv"
    det.to_csv(f, mode="a", header=not f.exists(), index=False)
    if MO_SKIP and len(fl):                # per-market mark-outs, for the PAPER_MO_SKIP filter
        g = fl[fl.mo_60_c.notna()].assign(mo_w=lambda x: x.mo_60_c * x["size"], mo_sh=lambda x: x["size"])
        g = g.groupby("token")[["mo_w", "mo_sh"]].sum().reset_index().assign(hour=key)
        fm = d / "markouts.csv"
        g.to_csv(fm, mode="a", header=not fm.exists(), index=False)
    row = {"hour": key, "run": root.parent.name, "hours_covered": round(hours, 3), "markets": int((res.rate_per_day > 0).sum()),
            "fills": len(fl), "notional": round(float(res.notional.sum()), 2),
            "reward": round(float(res.reward.sum()), 4), "reward_pes": round(float(res.reward_pes.sum()), 4),
            "reward_opt": round(float(res.reward_opt.sum()), 4), "fill_pnl": round(float(res.pnl_mark.sum()), 4),
            "net": round(float(res.reward.sum() + res.pnl_mark.sum()), 4),
            "net_pes": round(float(res.reward_pes.sum() + res.pnl_mark.sum()), 4),
            "mo60_c": round(float((fl.mo_60_c * fl["size"]).sum() / fl["size"].sum()), 3) if len(fl) else np.nan,
            "inventory_usd": round(inv_usd, 2), "inventory_liq": round(_inv_liq(state), 2),
            "open_positions": len(state["pos"]),
            "capital_bids": round(float(res.loc[res.rate_per_day > 0, "capital"].sum()), 0)}
    if EXIT_UNREC_H:
        for k in ("fill_pnl", "net", "net_pes"):
            row[k] = round(row[k] + ex_pnl, 4)
        row["exits"], row["exit_pnl"] = ex_n, round(ex_pnl, 4)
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
         f"Strategy{' (frozen)' if PAPER_PARAMS.name == 'paper_rw_1back_jump' else ''}: `{PAPER_PARAMS.name}`. Size {PAPER_PARAMS.size:g} shares a side (or the market's minimum, if larger), {('exit quote 1 tick closer while inventory is above $' + format(PAPER_PARAMS.guard_usd, ',.0f') + ', ') if PAPER_PARAMS.guard_usd and PAPER_PARAMS.exit_ticks else ''}{PAPER_PARAMS.ticks_back} tick behind the best, "
         f"quotes pulled {PAPER_PARAMS.pull_ms // 1000} s after a {PAPER_PARAMS.jump_c:g}c mid jump, inventory cap {PAPER_PARAMS.inv_cap:g} shares.",
         f"No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started {st.get('started')}.", "",
         "## Since start", *block(led), "",
         f"- **Open inventory now:** ${led.inventory_usd.iloc[-1]:,.2f} across {int(led.open_positions.iloc[-1])} tokens. Its marks are included in the fill PnL.",
         *([f"- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the "
            f"recorded book, unsold shares at $0): ${led.net.sum() + led.inventory_liq.iloc[-1] - led.inventory_usd.iloc[-1]:,.2f}, "
            f"pessimistic ${led.net_pes.sum() + led.inventory_liq.iloc[-1] - led.inventory_usd.iloc[-1]:,.2f}. "
            f"Inventory at liquidation ${led.inventory_liq.iloc[-1]:,.2f} against ${led.inventory_usd.iloc[-1]:,.2f} at mid."]
           if "inventory_liq" in led and led.inventory_liq.iloc[-1] == led.inventory_liq.iloc[-1] else []),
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


_NET_ROWS = None


def _net_rank(rank: dict, key: str, k: int, src_dir: Path) -> dict:
    """PAPER_RANK_NET=k: re-score the full run's ranking by net (reward + fill PnL) per $ of resting bids per
    hour over the last k hours of the full run's markets.csv, up to and including hour `key`."""
    global _NET_ROWS
    if _NET_ROWS is None:
        m = pd.read_csv(src_dir / "markets.csv", dtype={"token": str, "hour": str}, usecols=["hour", "token", "net"])
        _NET_ROWS = m
    hrs = sorted(h for h in _NET_ROWS.hour.unique() if h <= key)[-k:]
    w = _NET_ROWS[_NET_ROWS.hour.isin(hrs)].groupby("token").net.sum()
    return {t: {"y": float(w.get(t, 0.0)) / v["capital"] / len(hrs), "capital": v["capital"]}
            for t, v in rank.items() if v["capital"] > 0}


def _ranking(res: pd.DataFrame) -> dict:
    """Reward per $ of resting bids by market in this hour, for choosing the next hour's markets."""
    r = res[(res.rate_per_day > 0) & (res.capital > 0)]
    return {t: {"y": float(rw / cap), "capital": float(cap)} for t, rw, cap in zip(r.token, r.reward, r.capital)}


# "_safe" variants (2026-12-18): skip markets whose outcome is a number traders can watch live (views,
# temperatures, tweet counts, box office, crypto prices), and markets or subjects that already lost on fills
# in this account (the account's own markets.csv), so bad markets drop out by themselves.
LIVE_DATA = re.compile(r"views|temperature|°|tweet|posts|box office|opening weekend|gross|rotten tomatoes|"
                       r"bitcoin|ethereum|solana|\bxrp\b|\bbtc\b|\beth\b|fdv|market cap|price of|close above|close at|"
                       r"\bstock|s&p|nasdaq|earnings|streams|followers|subscribers|netflix|billboard|app store|spotify|"
                       r"rainfall|precipitation|snow|earthquake|fear & greed|mrbeast|\bsay\b|mention", re.I)
# 2026-12-19: aligned with the tail recorder's TAIL_LIVE (gross, posts, "say", mentions, stock prices, chart
# rankings such as Netflix or Billboard), except economic releases, which stay quoted (net positive so far).
# test override (2026-12-19): from this hour key on ('YYYYMMDD/HH'), the bankroll account winds down: it opens no
# new market and quotes only the side that pairs off each held position (measures an orderly exit)
WIND_FROM = os.getenv("PAPER_WIND_FROM") or ""
# patient exit: during the wind-down the pairing quote moves this many ticks closer (2 = one tick inside the best
# when the spread allows, never crossing), so exits rest at or near mid instead of 1 tick behind the best
WIND_EXIT_TICKS = int(os.getenv("PAPER_WIND_EXIT_TICKS") or 0)
# test override (2026-12-19): "_safe" variants quote only pools paying at least this many $ a day
MIN_RATE = float(os.getenv("PAPER_MIN_RATE") or 0)
SAFE_TOKEN_LOSS = float(os.getenv("PAPER_SAFE_TOKEN_LOSS") or -20.0)    # $ of fill PnL so far: a market below
                                                                         # this is not quoted again
SAFE_CLUSTER_LOSS = float(os.getenv("PAPER_SAFE_CLUSTER_LOSS") or -40.0)  # the same for a subject (cluster_key)
# (2026-12-21: both thresholds can be overridden by env, to test how fast losing markets are dropped)
SAFE_MAX_CAPITAL = 400.0      # $ of resting bids one market needs: skips markets with a huge minimum size
                              # (one fill of a 1,000-share minimum is a $1,000 position)


def _safe_skip(d: Path, meta: dict) -> set:
    f = d / "markets.csv"
    if not f.exists():
        return set()
    mk = pd.read_csv(f, dtype={"token": str})
    tok = mk.groupby("token").pnl_mark.sum()
    cl = mk.assign(cl=[cluster_key((meta.get(t) or {}).get("event_slug") or t) for t in mk.token]).groupby("cl").pnl_mark.sum()
    bad_cl = set(cl[cl < SAFE_CLUSTER_LOSS].index)
    out = set(tok[tok < SAFE_TOKEN_LOSS].index) | {t for t, m in meta.items()
                                                   if cluster_key(m.get("event_slug") or t) in bad_cl}
    fm = d / "markouts.csv"
    if MO_SKIP and fm.exists():
        g = pd.read_csv(fm, dtype={"token": str}).groupby("token")[["mo_w", "mo_sh"]].sum()
        g = g[g.mo_sh >= MO_SKIP[1]]
        out |= set(g[g.mo_w / g.mo_sh < -MO_SKIP[0]].index)
    return out


# research switch (2026-12-20, sleeves): PAPER_EXCLUDE_FROM = the bankroll dir of another account (sleeve 1). Each
# hour this account skips every market that account quoted or held in the same hour (its markets.csv), so two budgets
# in one wallet never share a market. Sleeve 1 has priority: a market this account holds and sleeve 1 enters turns
# reduce-only here (through _safe_blocked). Needs a "_safe" variant (the skip list).
EXCL_FROM = os.getenv("PAPER_EXCLUDE_FROM")
_EXCL: dict | None = None


def _excluded(key: str) -> set:
    global _EXCL
    if _EXCL is None:
        mk = pd.read_csv(Path(EXCL_FROM) / "markets.csv", dtype={"hour": str, "token": str})
        _EXCL = {h: set(g.token) for h, g in mk.groupby("hour")}
    return _EXCL.get(key, set())


def _safe_blocked(state: dict, meta: dict, skip: set) -> set:
    """Held markets the "_safe" filter would not pick (skip list or LIVE_DATA). Fix of 2026-12-19: before it,
    a held market kept quoting both sides after the filter blocked it, so its position could keep growing."""
    if os.getenv("PAPER_BLOCKED_BOTH"):        # the old behaviour, to reproduce earlier results
        return set()
    out = set()
    for t in state["pos"]:
        m = meta.get(t) or {}
        if t in skip or LIVE_DATA.search(str(m.get("question") or "") + " " + str(m.get("event_slug") or "")):
            out.add(t)
    return out


# cash by reward rank (2026-12-21, research switch): PAPER_CASH_PRIO=1 with the cash limit holds back, for each
# picked market, the unreserved part of the cash every better-ranked picked market needs (mmsim cash_prio). The need
# is the ranking's capital scaled to the order size, as in _pick. Held markets that were not picked rank last.
CASH_PRIO = os.getenv("PAPER_CASH_PRIO", "0") not in ("", "0")
# re-rank every 15 minutes (2026-12-21, idea 6 research): PAPER_RANK_Q = json {tag: {"h": hourly ranking, "q": [4
# quarter rankings]}} from data/state/fills_1220/ideas/rank15.py (fresh all-pools replays). Mode "q": quarter i of an
# hour picks markets from the ranking of the quarter before it (quarter 0 from the previous hour's quarter 3); a market
# out of the current pick only pairs off (mmsim active_sched). Mode "h" (control): one pick per hour from the fresh
# hourly ranking of the previous hour.
RANK_Q = json.loads(Path(os.getenv("PAPER_RANK_Q")).read_text()) if os.getenv("PAPER_RANK_Q") else None
RANK_Q_MODE = os.getenv("PAPER_RANK_Q_MODE") or "q"


def _cash_prio(rank: dict, pick: set, meta: dict, prm: Params | None = None) -> dict:
    prm = prm or PAPER_PARAMS
    out = {}
    for i, t in enumerate(sorted(pick, key=lambda t: -rank.get(t, {}).get("y", 0.0))):
        cap = float(rank.get(t, {}).get("capital", 0.0))
        mins = float((meta.get(t) or {}).get("rewards_min_size") or 0)
        cap *= max(prm.size, mins) / max(100.0, mins)
        out[t] = (i, cap)
    return out


def _pick(rank: dict, budget: float, meta: dict | None = None, prm: Params | None = None,
          held: set | None = None, skip: set | None = None, min_rate: float | None = None) -> set:
    """Best reward per $ first, as many markets as the budget holds. The ranking's capital is at the
    all-pools size (100 shares); for a smaller size (the small variants, given meta) it is scaled to
    max(size, min) / max(100, min), markets with a large minimum are skipped and each event is capped."""
    prm = prm or PAPER_PARAMS
    min_rate = MIN_RATE if min_rate is None else min_rate      # live_maker passes its profile's value
    small = meta is not None and prm.size < 100
    v2 = prm.name.endswith(("_v2", "_v3"))
    max_min = SMALL_V2_MAX_MIN_SIZE if v2 else SMALL_MAX_MIN_SIZE
    out, used, per_event = set(), 0.0, defaultdict(float)
    if v2 and held and meta is not None:
        # markets with open inventory quote anyway (both sides at their size): charge them first
        for t in held:
            m = meta.get(t)
            if m is None:
                continue
            c = max(prm.size, float(m.get("rewards_min_size") or 0)) * 1.0
            out.add(t)
            used += c
            per_event[m.get("event_slug") or t] += c
    safe = prm.name.endswith("_safe") and meta is not None
    per_theme: dict = defaultdict(float)
    if THEME_CAP and meta is not None:         # held markets keep quoting: they use up their theme's share first
        for t in held or ():
            if t in meta:
                per_theme[_theme(meta[t])] += (rank.get(t) or {"capital": 100.0})["capital"]
    for t, v in sorted(rank.items(), key=lambda kv: -kv[1]["y"]):
        cap = v["capital"]
        ev = None
        if ONLY_RE is not None and (meta is None or not ONLY_RE.search(str((meta.get(t) or {}).get("question") or ""))):
            continue
        if t in TOX_SKIP:
            continue
        if MAX_SPREAD_C is not None and meta is not None and float((meta.get(t) or {}).get("spread") or 0) * 100 > MAX_SPREAD_C + 1e-9:
            continue
        if safe:
            m = meta.get(t)
            if m is None or t in (skip or set()) or cap > SAFE_MAX_CAPITAL or LIVE_DATA.search(str(m.get("question") or "") + " " + str(m.get("event_slug") or "")):
                continue
            if min_rate and float(m.get("rate_per_day") or 0) < min_rate:
                continue
        if small:
            m = meta.get(t)
            if m is None:
                continue
            mins = float(m.get("rewards_min_size") or 0)
            if mins > max_min:
                continue
            cap *= max(prm.size, mins) / max(100.0, mins)
            ev = m.get("event_slug") or t
            if per_event[ev] + cap > SMALL_EVENT_CAP * BANKROLL:
                continue
        if prm.size > 100 and meta is not None and meta.get(t) is not None:
            # the ranking's capital is at 100 shares: scale it to the larger order size
            mins = float(meta[t].get("rewards_min_size") or 0)
            cap *= max(prm.size, mins) / max(100.0, mins)
        if t in out or v["y"] <= 0 or used + cap > budget:
            continue
        if THEME_CAP and meta is not None and meta.get(t) is not None and t not in (held or ()):
            th = _theme(meta[t])
            if per_theme[th] + cap > max(THEME_CAP * BANKROLL, cap) + 1e-9:
                continue
            per_theme[th] += cap
        out.add(t)
        used += cap
        if ev is not None:
            per_event[ev] += cap
    return out


def _book(d: Path, state: dict, row: dict | None, key: str, label: str) -> None:
    state["started"] = state["started"] or key
    if row:
        f = d / "ledger.csv"
        new = pd.DataFrame([row])
        if f.exists() and f.read_text().split("\n", 1)[0].split(",") != list(new.columns):
            # the columns changed (e.g. inventory_liq added 2026-12-19): rewrite the file with the union
            pd.concat([pd.read_csv(f, dtype={"hour": str}), new], ignore_index=True).to_csv(f, index=False)
        else:
            new.to_csv(f, mode="a", header=not f.exists(), index=False)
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
    # Ranking history: the market ranking after each hour, saved so a research variant can replay the
    # bankroll account alone with the same market choice (PAPER_RANK_FROM = the PAPER_DIR of a full run).
    hist_f = PAPER_DIR / "ranking_hist.json"
    hist = json.loads(hist_f.read_text()) if hist_f.exists() else {}
    rank_from = os.getenv("PAPER_RANK_FROM")
    prev_tag = None
    src = json.loads((Path(rank_from) / "ranking_hist.json").read_text()) if rank_from else None
    for sk, root, key in _hours(REC_DIR):
        tag = f"{root.parent.name}:{key}"
        if tag in done:
            continue
        warm = start_after and sk[:10] <= start_after
        if src is not None and tag not in src:
            if not warm:                                  # the full run has not reached this hour yet
                print(f"paper: {tag} not yet ranked by PAPER_RANK_FROM; stopping here", flush=True)
                break
            state["done"].append(tag)                     # before the forward start: nothing to replay
            bstate["done"].append(tag)
            continue
        if src is not None:                               # bankroll account only, ranking taken from the full run
            if not warm and rank:
                # markets first, then the book of the quoted and held markets only (both tokens of each):
                # the bankroll account quotes a few markets, so reading the whole hour's book is the slow part
                comp, meta = load_meta(root, only=key)
                skip = _safe_skip(BANK_DIR, meta) if PAPER_PARAMS.name.endswith("_safe") else None
                if skip is not None and END_CUT_H:
                    skip |= _near_end(meta, key, END_CUT_H)
                if skip is not None and MIN_DAYS:
                    skip |= _near_end(meta, key, MIN_DAYS * 24)
                if skip is not None and EXCL_FROM:
                    skip |= _excluded(key)
                if skip is not None and SKIP_TOKENS:
                    skip |= SKIP_TOKENS
                if skip is not None and ONLY_TOKENS is not None:
                    skip |= (set(meta) | set(bstate["pos"])) - ONLY_TOKENS.get(key, set())
                if TOX:
                    _tox_hour(key, meta)
                pick = _pick(_boosted(rank, key), BANKROLL - _inv_usd(bstate), meta, held=set(bstate["pos"]), skip=skip)
                sched = None
                if RANK_Q is not None and prev_tag in RANK_Q and tag in RANK_Q:
                    budget, held0 = BANKROLL - _inv_usd(bstate), set(bstate["pos"])
                    if RANK_Q_MODE == "h":               # control: fresh hourly ranking of the previous hour
                        pick = _pick(RANK_Q[prev_tag]["h"], budget, meta, held=held0, skip=skip)
                    else:                                # quarter re-rank: q0 from the previous hour's last quarter
                        rs = [RANK_Q[prev_tag]["q"][3]] + RANK_Q[tag]["q"][:3]
                        picks = [_pick(r, budget, meta, held=held0, skip=skip) for r in rs]
                        h0 = int(pd.Timestamp(f"{key[:4]}-{key[4:6]}-{key[6:8]} {key[9:11]}:00", tz="UTC").value // 10**6)
                        sched = [(h0 + i * 900_000, picks[i] | held0) for i in range(4)]
                        pick = set().union(*picks)
                blocked = _safe_blocked(bstate, meta, skip) if skip is not None else None
                if WIND_FROM and key >= WIND_FROM:    # wind-down test: no new markets, held ones only pair off
                    pick, blocked = set(), set(bstate["pos"])
                    if WIND_EXIT_TICKS and PAPER_PARAMS.exit_ticks != WIND_EXIT_TICKS:
                        import dataclasses
                        globals()["PAPER_PARAMS"] = dataclasses.replace(PAPER_PARAMS, exit_ticks=WIND_EXIT_TICKS)
                if WALLET_PULL:
                    _wallet_hour(key, meta)
                keep = set(pick) | set(bstate["pos"]) | set(blocked or ())
                keep |= {comp[t] for t in keep if t in comp}
                rec = load(root, only=key, keep_tokens=keep, extras=False, markets=(comp, meta))
                cash = max((CASH_USD or BANKROLL) - _inv_usd(bstate), 0.0) if CASH_LIMIT else None
                prio = _cash_prio(rank, pick, meta) if CASH_PRIO and CASH_LIMIT else None
                brow, _ = step(rec, root, key, bstate, BANK_DIR, tokens=pick, reduce_only=blocked, cash=cash,
                               cash_prio=prio, active_sched=sched)
                _book(BANK_DIR, bstate, brow, key, f"bankroll {BANKROLL:,.0f}")
            state["done"].append(tag)
            bstate["done"].append(tag)
            rank = src[tag]
            prev_tag = tag
            if os.getenv("PAPER_RANK_NET"):
                rank = _net_rank(rank, key, int(os.getenv("PAPER_RANK_NET")), Path(rank_from))
        elif warm:                                        # used to choose the strategy: not part of the forward test
            rec = load(root, only=key)
            res, _ = simulate(rec, PAPER_PARAMS)
            rank = _ranking(res)
            state["done"].append(tag)
            bstate["done"].append(tag)
        else:
            rec = load(root, only=key)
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
        hist[tag] = rank
        if src is None:                                   # a bankroll-only run copies src: written once at the end
            hist_f.write_text(json.dumps(hist))
        rank_f.write_text(json.dumps(rank))
        (PAPER_DIR / "state.json").write_text(json.dumps(state))
        (BANK_DIR / "state.json").write_text(json.dumps(bstate))
        new += 1
    if src is not None and new:
        hist_f.write_text(json.dumps(hist))
    for d in (PAPER_DIR, BANK_DIR):
        if (d / "ledger.csv").exists():
            print(f"scorecard {scorecard(d)}")
    if not new:
        print("paper: no new hours")
