"""Polymarket sports fees and rebate tiers. Sources: docs trading/fees, programs/taker-rebates,
programs/maker-rebates, changelog/predictions (read 2026-12-24)."""
from __future__ import annotations

SPORTS_RATE_CHANGE = 1783641600      # 2026-07-10 00:00 UTC: 0.03 -> 0.05
REBATE_REGIME_CHANGE = 1795219140    # 2026-11-20 23:59 UTC: the tiers below replaced the older program

TAKER_TIERS = ((75e6, .60), (10e6, .50), (4e6, .40), (1e6, .25), (200e3, .10))
MAKER_TIERS = ((10e6, .15), (4e6, .10), (1e6, .07), (200e3, .03))


def sports_fee_rate(ts: float) -> float:
    return 0.05 if ts >= SPORTS_RATE_CHANGE else 0.03


def taker_fee(shares: float, price: float, rate: float) -> float:
    return round(shares * rate * price * (1 - price), 5)


def taker_wv(shares: float, price: float) -> float:
    return shares * price * (1 - price)


maker_wv = taker_wv     # the two programs use the same formula, but volumes count separately


def _tier(wv: float, tiers) -> float:
    return next((rate for floor, rate in tiers if wv >= floor), 0.0)


def taker_rebate_rate(wv30: float) -> float:
    """Standard rate since REBATE_REGIME_CHANGE. Not valid for earlier dates."""
    return _tier(wv30, TAKER_TIERS)


def maker_rebate_rate(wv30: float) -> float:
    """Standard rate since REBATE_REGIME_CHANGE. Not valid for earlier dates."""
    return _tier(wv30, MAKER_TIERS)
