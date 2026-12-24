"""Final-score distribution when goal rates depend on the lead (rates learned from past matches, config/goal_rates.json).

Both teams share one clock, so the distribution depends only on the two goal expectations and the current lead, not on the minute.
Prices are Poisson prices plus a correction from a table; the fit repeats: remove the correction, fit Poisson, update the correction.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from .soccer import MAXG, fit, goal_grid, price

_G = np.exp(np.linspace(np.log(.02), np.log(4.5), 26))
_I, _J = np.meshgrid(range(MAXG + 1), range(MAXG + 1), indexing="ij")


def final_distribution(mu_home: float, mu_away: float, lead: int, factor: dict[int, float], steps: int = 48) -> np.ndarray:
    """P[further home goals, further away goals]; mu are expectations at factor 1. Fourth-order steps of the birth process."""
    d = np.clip(_I - _J + lead, -3, 3)
    fh, fa = np.vectorize(factor.get)(d) * mu_home / steps, np.vectorize(factor.get)(-d) * mu_away / steps
    p = np.zeros((MAXG + 1, MAXG + 1))
    p[0, 0] = 1
    for _ in range(steps):
        term = p
        for k in (1, 2, 3, 4):
            h, a = term * fh, term * fa
            term = -h - a
            term[1:] += h[:-1]
            term[-1] += h[-1]
            term[:, 1:] += a[:, :-1]
            term[:, -1] += a[:, -1]
            term = term / k
            p = p + term
    return p


class Shape:
    def __init__(self, factor: dict[int, float]):
        self.factor, self._table = factor, {}

    @classmethod
    def load(cls, path: Path) -> "Shape":
        d = json.loads(Path(path).read_text())
        c = dict(zip(d["names"], d["coef"]))
        return cls({k: float(np.exp(c.get(f"lead {k:+d}", 0.0))) for k in range(-3, 4)})

    def _diff(self, lead: int) -> np.ndarray:
        """Distribution minus independent Poisson on the grid of expectations."""
        lead = int(np.clip(lead, -3 - MAXG, 3 + MAXG))
        if lead not in self._table:
            from .soccer import _pois
            pois = _pois(_G)
            self._table[lead] = np.stack([np.stack([final_distribution(x, y, lead, self.factor) - np.outer(pois[i], pois[j]) for j, y in enumerate(_G)])
                                          for i, x in enumerate(_G)])
        return self._table[lead]

    def correction(self, mu: np.ndarray, grid: np.ndarray, lead: int) -> np.ndarray:
        """[time, market] price correction, bilinear in log expectations."""
        t = np.einsum("mij,xyij->xym", grid, self._diff(lead))
        q = (np.log(np.clip(mu, _G[0], _G[-1])) - np.log(_G[0])) / (np.log(_G[1]) - np.log(_G[0]))
        k = np.minimum(q.astype(int), len(_G) - 2)
        u, v = (q - k).T[:, :, None]
        a, b = k.T
        small = np.minimum(1, mu.max(1) / _G[0])[:, None]
        return small * ((1 - u) * (1 - v) * t[a, b] + u * (1 - v) * t[a + 1, b] + (1 - u) * v * t[a, b + 1] + u * v * t[a + 1, b + 1])

    def fit(self, mid: np.ndarray, w: np.ndarray, markets: list, h: int, a: int, rounds: int = 4) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Returns expectations, weighted mean squared error and fair prices."""
        grid, mu, c = goal_grid(markets, h, a), None, 0.0
        for _ in range(rounds):
            mu, cost = fit(mid - c, w, grid, start=mu)
            c = self.correction(mu, grid, h - a)
        mu, cost = fit(mid - c, w, grid, start=mu)
        return mu, cost, price(mu, grid)[0] + c
