"""Fair prices as a live system would have them: everything at time t uses quotes up to t only, the score included.

The score is followed by a forward filter: the cheapest path of scores so far, where a goal has a price. After a change of score, and
while the model does not fit the prices (a goal or VAR check under way), `ok` is False and nothing should be quoted.
"""
from __future__ import annotations

import numpy as np

from .shape import Shape
from .soccer import fit, goal_grid, leave_one_out, price

PAUSE_S, MAX_ERR, SWITCH, CAP, EVERY = 150.0, .02, .006, .01, 2


def weights(bid: np.ndarray, ask: np.ndarray) -> np.ndarray:
    s = ask - bid
    ok = (bid > 0) & (ask < 1) & (s > 0) & (s <= .10)
    return np.where(ok, 1 / ((np.where(ok, s, 1) / 2) ** 2 + .005 ** 2) / 1e4, 0.0)


def _moves(scores: list[tuple[int, int]]) -> np.ndarray:
    m = np.full((len(scores), len(scores)), np.inf)
    for i, (h, a) in enumerate(scores):
        for j, (h2, a2) in enumerate(scores):
            d = (h2 - h, a2 - a)
            m[i, j] = 0 if d == (0, 0) else SWITCH if d in ((1, 0), (0, 1)) else 3 * SWITCH if d in ((-1, 0), (0, -1)) else np.inf
    return m


def live_fair(t: np.ndarray, bid: np.ndarray, ask: np.ndarray, markets: list, shape: Shape, most: tuple[int, int]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """-> score [time, 2], fair price of each market from the OTHER markets [time, market], usable [time]. `most`: highest score considered."""
    w, mid = np.nan_to_num(weights(bid, ask)), (bid + ask) / 2
    enough = (w > 0).sum(1) >= 4
    scores = [(h, a) for h in range(most[0] + 1) for a in range(most[1] + 1)]
    cost = np.stack([np.where(enough[::EVERY], fit(mid[::EVERY], w[::EVERY], goal_grid(markets, *s), steps=12)[1], 0) for s in scores], 1)
    cost, move = np.minimum(cost, CAP), _moves(scores)
    best, path = np.where(np.arange(len(scores)) == scores.index((0, 0)), 0.0, np.inf), np.zeros(len(cost), int)
    for i, c in enumerate(cost):
        best = (best[:, None] + move).min(0) + c
        best -= best.min()
        path[i] = best.argmin()
    path = np.repeat(path, EVERY)[:len(t)]
    fair, err = np.full(mid.shape, np.nan), np.full(len(t), np.inf)
    for k in np.unique(path):
        idx = np.flatnonzero((path == k) & enough)
        grid = goal_grid(markets, *scores[k])
        for part in np.array_split(idx, max(1, len(idx) // 1500)):
            if len(part):
                mu, err[part], f = shape.fit(mid[part], w[part], markets, *scores[k])
                fair[part] = mid[part] - leave_one_out(mid[part] - (f - price(mu, grid)[0]), w[part], mu, grid)
    ok = err < MAX_ERR ** 2
    for i in np.flatnonzero(np.diff(path)) + 1:
        ok &= ~((t >= t[i]) & (t < t[i] + PAUSE_S))
    return np.array(scores)[path], fair, ok
