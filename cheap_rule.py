"""The frozen rule of the cheap-level paper test: fair price, gap, coin move, exit. No internet access, no state.

A "dip to / reach $K" market pays 1 when the coin touches K before the end. Without drift its price is 2 N(-|ln(K/S)| / (v sqrt(T))).
Each market price gives a volatility v; all levels and dates of one coin are fitted together and each level is priced from the others.
Same formulas as the replay (rustbot/research/f705/cont3.py), tested against it. Side 0 = Yes, 1 = No. Prices in dollars, times in seconds."""
import math, statistics

import numpy as np

YEAR, DAY, HOUR = 31536000, 86400, 3600
EDGE, EXTRA_EDGE, MOVE = .02, .06, 30.0                 # 2c, 6c, 0.30%
LOW, HIGH, MIN_LEFT, MIN_LEVELS = .03, .97, DAY, 10
FIT_VOLUME, BUY_VOLUME = 20_000, 40_000
VOL_AGE, WIDEST = 1800, .04                             # a volatility is used for 30 minutes; middle price only when the book is at most 4c wide
_Z = np.linspace(-8, 8, 32001)
_P = np.array([.5 * math.erfc(-z / 2 ** .5) for z in _Z])


def implied_vol(S, K, p, T):
    p = np.asarray(p, float)
    z = -np.interp(np.clip(p, 1e-4, .9999) / 2, _P, _Z)
    return np.where((p > .01) & (p < .99), np.abs(np.log(S / np.asarray(K, float))) / z / np.sqrt(np.maximum(T, 1) / YEAR), np.nan)


def fair(S, K, v, T):
    s = np.maximum(np.asarray(v, float) * np.sqrt(np.maximum(T, 1) / YEAR), 1e-5)
    return np.minimum(1, 2 * np.interp(-np.abs(np.log(S / np.asarray(K, float))) / s, _Z, _P))


def fit(S, K, dip, T, v):
    """Volatility of every level as the OTHER levels see it; None with fewer than 10 levels."""
    if len(K) < MIN_LEVELS:
        return None
    x = np.log(np.asarray(K, float) / S) / np.sqrt(np.asarray(T, float) / YEAR)
    A = np.column_stack([np.ones(len(x)), x, x * x, np.asarray(dip, float), np.log(np.asarray(T, float) / DAY)])
    y = np.log(v)
    G = np.linalg.inv(A.T @ A + 1e-6 * np.eye(5))
    own = np.einsum("ij,jk,ik->i", A, G, A)
    return np.exp(y - (y - A @ (G @ (A.T @ y))) / np.maximum(1 - own, .2))


def usual_gap(readings, now):
    g = [x for t, x in readings if 0 < now - t <= DAY]
    return statistics.median(g) if len(g) >= 12 else None


def gap(side, fair_yes, usual, price):
    """How cheap `price` is: against the fair price and against the level's own usual gap; the smaller counts."""
    sign = 1 - 2 * side
    q = (fair_yes if side == 0 else 1 - fair_yes) - price
    return min(q, q - sign * usual)


def max_pay(side, fair_yes, usual, edge):
    return (fair_yes if side == 0 else 1 - fair_yes) - edge - max(0.0, (1 - 2 * side) * usual)


def move(ty, side, S, S15):
    return ((1 if ty == "reach" else -1) * (1 - 2 * side)) * 1e4 * math.log(S / S15)


def next_step(kind, bought, checked, now, gap_now):
    """("wait" | "keep" | "sell", number of 24-hour looks done). gap_now: how cheap our side still is at the middle price, None when unknown."""
    n = int((now - bought) // DAY)
    if n < 1:
        return "wait", checked
    if kind == "24h" or n >= 5:
        return "sell", checked
    if n <= checked:
        return "wait", checked
    return ("keep", n) if gap_now is not None and gap_now >= 0 else ("sell", n)
