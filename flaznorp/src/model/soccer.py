"""One score model for all full-time markets of a soccer match.

Goals still to come are Poisson with means (mu_home, mu_away). Together with the current score they price every market whose payoff
depends on the final score. The two means are fitted to all markets at once; a market's distance from that fit is its mispricing.
Batches: rows are moments in time with the same current score, columns are markets.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from math import lgamma

import numpy as np

MAXG = 12                     # further goals per side that are priced
_K = np.arange(MAXG + 1)
_LF = np.array([lgamma(k + 1) for k in _K])


@dataclass(frozen=True)
class Market:
    slug: str
    kind: str
    line: float = 0.0
    other: int = 0

    def pays(self, h, a):
        """1 if the first outcome wins with final score h - a (numbers or arrays)."""
        k, x = self.kind, self.line
        r = (h > a if k == "home" else a > h if k == "away" else h == a if k == "draw" else h + a > x if k == "total" else h - a > x if k == "spread_home"
             else a - h > x if k == "spread_away" else h > x if k == "team_home" else a > x if k == "team_away"
             else (h > 0) & (a > 0) if k == "btts" else (h == x) & (a == self.other))
        return np.asarray(r).astype(float)


def parse_slug(slug: str, base: str) -> Market | None:
    s = slug[len(base):].lstrip("-")
    teams = base.split("-")[1:-3]
    if len(teams) == 2 and s in teams and teams[0] != teams[1]:
        return Market(slug, "home" if s == teams[0] else "away")
    if s in ("draw", "btts"):
        return Market(slug, s)
    if m := re.fullmatch(r"(total|spread-home|spread-away|team-total-home|team-total-away)-(\d+)pt5", s):
        kind = {"total": "total", "spread-home": "spread_home", "spread-away": "spread_away", "team-total-home": "team_home", "team-total-away": "team_away"}[m[1]]
        return Market(slug, kind, int(m[2]) + .5)
    if m := re.fullmatch(r"exact-score-(\d+)-(\d+)", s):
        return Market(slug, "exact", int(m[1]), int(m[2]))
    return None


def goal_grid(markets: list[Market], h: int, a: int) -> np.ndarray:
    """Payoffs [market, further home goals, further away goals] from the current score h - a."""
    i, j = np.meshgrid(_K, _K, indexing="ij")
    return np.stack([m.pays(h + i, a + j) for m in markets])


def _pois(mu: np.ndarray) -> np.ndarray:
    p = np.exp(_K * np.log(np.maximum(mu, 1e-9))[:, None] - mu[:, None] - _LF)
    p[:, -1] += 1 - p.sum(1)
    return p


def _slope(p: np.ndarray) -> np.ndarray:
    d = -p.copy()
    d[:, 1:] += p[:, :-1]
    d[:, -1] = -d[:, :-1].sum(1)
    return d


def price(mu: np.ndarray, grid: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """mu [time, 2] -> prices [time, market] and their derivatives [time, market, 2]."""
    ph, pa = _pois(mu[:, 0]), _pois(mu[:, 1])
    m, n, _ = grid.shape
    by_h = np.einsum("mij,tj->tmi", grid, pa)
    p = np.einsum("tmi,ti->tm", by_h, ph)
    dh = np.einsum("tmi,ti->tm", by_h, _slope(ph))
    da = np.einsum("tmi,ti->tm", np.einsum("mij,tj->tmi", grid, _slope(pa)), ph)
    return p, np.stack([dh, da], -1)


def _normal(d: np.ndarray, w: np.ndarray, ridge: float = 1e-9) -> np.ndarray:
    return np.einsum("tma,tm,tmb->tab", d, w, d) + ridge * np.eye(2)


def fit(mid: np.ndarray, w: np.ndarray, grid: np.ndarray, start: np.ndarray | None = None, steps: int = 25) -> tuple[np.ndarray, np.ndarray]:
    """Weighted least squares for mu at each time (Levenberg-Marquardt in log mu). Returns mu and the weighted mean squared error."""
    mid, w = np.nan_to_num(mid), np.where(np.isfinite(mid), w, 0.0)
    x = np.log(np.full((len(mid), 2), .7) if start is None else np.maximum(start, 1e-4))
    lam = np.full(len(mid), 1e-2)
    p, d = price(np.exp(x), grid)
    cost = (w * (mid - p) ** 2).sum(1)
    for _ in range(steps):
        d = d * np.exp(x)[:, None, :]
        a = np.einsum("tma,tm,tmb->tab", d, w, d)
        b = np.einsum("tma,tm->ta", d, w * (mid - p))
        diag = np.einsum("taa->ta", a)
        a = a + (lam[:, None] * diag + 1e-12)[:, :, None] * np.eye(2)
        nx = np.clip(x + np.clip(np.linalg.solve(a, b[..., None])[..., 0], -1, 1), -9, 2.3)
        np_, nd = price(np.exp(nx), grid)
        nc = (w * (mid - np_) ** 2).sum(1)
        ok = nc <= cost
        gain = np.max(np.where(ok, cost - nc, 0) / np.maximum(cost, 1e-12))
        x, p, cost = np.where(ok[:, None], nx, x), np.where(ok[:, None], np_, p), np.where(ok, nc, cost)
        d = np.where(ok[:, None, None], nd, price(np.exp(x), grid)[1])
        lam = np.where(ok, lam * .3, lam * 8)
        if gain < 1e-6 and ok.any():
            break
    return np.exp(x), cost / np.maximum(w.sum(1), 1e-12)


def leave_one_out(mid: np.ndarray, w: np.ndarray, mu: np.ndarray, grid: np.ndarray) -> np.ndarray:
    """Market minus the model fitted to the OTHER markets (first-order formula), so a market never confirms itself."""
    p, d = price(mu, grid)
    w = np.where(np.isfinite(mid), w, 0.0)
    inv = np.linalg.inv(_normal(d, w))
    h = w * np.einsum("tma,tab,tmb->tm", d, inv, d)
    return (mid - p) / np.maximum(1 - h, .05)
