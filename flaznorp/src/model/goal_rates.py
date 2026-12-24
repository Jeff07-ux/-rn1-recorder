"""How goal rates change with minute, score and red cards, from past matches (ESPN).   python -m model.goal_rates

Poisson regression on 5-minute pieces. Team strength is a rolling rating that uses earlier matches only. Writes config/goal_rates.json.
"""
from __future__ import annotations

import json

import numpy as np

BIN = 5
LEADS = (-3, -2, -1, 1, 2, 3)


def exposures(m: dict) -> np.ndarray:
    """Rows: bin, side (1 home), lead of that side, own red cards, red cards of the other side, minutes, goals. A goal counts at the score before it."""
    ev = sorted([(min(max(g[0] / 60, 0.01), 89.99) if "+" not in g[1] else (44.99 if g[1].startswith("45") else 89.99), 0, bool(g[2])) for g in json.loads(m["goals"])]
                + [(min(max(r[0] / 60, 0.01), 89.99), 1, bool(r[2])) for r in json.loads(m["reds"])])
    cuts = [(float(b), 2, None) for b in range(BIN, 90 + BIN, BIN)]
    h = a = rh = ra = 0
    t, out, goals = 0.0, [], [0, 0]
    for at, kind, home in sorted(ev + cuts, key=lambda x: (x[0], x[1])):
        b = min(int(t // BIN), 17)
        if kind == 0:
            goals[0 if home else 1] += 1
        if at > t or sum(goals):
            out.append((b, 1, h - a, rh, ra, at - t, goals[0]))
            out.append((b, 0, a - h, ra, rh, at - t, goals[1]))
        if kind == 0:
            h, a = h + home, a + (not home)
        elif kind == 1:
            rh, ra = rh + home, ra + (not home)
        t, goals = at, [0, 0]
    return np.array(out, float)


def poisson_regression(x: np.ndarray, y: np.ndarray, exposure: np.ndarray, steps: int = 30) -> tuple[np.ndarray, np.ndarray]:
    b = np.zeros(x.shape[1])
    b[0] = np.log(y.sum() / exposure.sum())
    for _ in range(steps):
        mu = exposure * np.exp(x @ b)
        info = x.T @ (x * mu[:, None])
        d = np.linalg.solve(info + 1e-9 * np.eye(len(b)), x.T @ (y - mu))
        b += d
        if np.abs(d).max() < 1e-8:
            break
    return b, np.sqrt(np.diag(np.linalg.inv(info + 1e-9 * np.eye(len(b)))))


def rolling_strength(ms: list[dict], rate: float = .06) -> np.ndarray:
    """Log expected goals (home, away) before each match; `ms` sorted by date. Ratings move by `rate` times the goal surprise."""
    att, dfn, base, out = {}, {}, {}, []
    for m in ms:
        lg, h, a = m["league"], m["home_id"], m["away_id"]
        bh, ba = base.get(lg, (np.log(1.5), np.log(1.2)))
        eh, ea = bh + att.get(h, 0) + dfn.get(a, 0), ba + att.get(a, 0) + dfn.get(h, 0)
        out.append((eh, ea))
        sh, sa = np.clip(m["hs"] - np.exp(eh), -3, 3), np.clip(m["as"] - np.exp(ea), -3, 3)
        att[h], dfn[a] = att.get(h, 0) + rate * sh, dfn.get(a, 0) + rate * sh
        att[a], dfn[h] = att.get(a, 0) + rate * sa, dfn.get(h, 0) + rate * sa
        base[lg] = (bh + .01 * sh, ba + .01 * sa)
    return np.array(out)


def design(e: np.ndarray, own: np.ndarray, other: np.ndarray) -> tuple[np.ndarray, list[str]]:
    lead = np.clip(e[:, 2], -3, 3)
    cols = {"const": np.ones(len(e)), "home": e[:, 1], "own strength": own, "other strength": other}
    cols |= {f"minute {b * BIN}-{b * BIN + BIN}": (e[:, 0] == b).astype(float) for b in range(18) if b != 5}
    cols |= {f"lead {k:+d}": (lead == k).astype(float) for k in LEADS}
    cols |= {"own red": np.minimum(e[:, 3], 2), "other red": np.minimum(e[:, 4], 2)}
    return np.stack(list(cols.values()), 1), list(cols)


def main() -> None:
    import pyarrow.parquet as pq

    from common.config import ROOT, background, load
    background()
    ms = sorted(pq.read_table(load().data / "clean/matches.parquet").to_pylist(), key=lambda m: (m["date"], m["id"]))
    s = rolling_strength(ms)
    good = [i for i, m in enumerate(ms) if i > 5000 and sum(g[2] for g in json.loads(m["goals"])) == m["hs"] and sum(not g[2] for g in json.loads(m["goals"])) == m["as"]]
    parts = [exposures(ms[i]) for i in good]
    e = np.concatenate(parts)
    who = np.repeat(good, [len(p) for p in parts])
    home = e[:, 1] == 1
    own, other = np.where(home, s[who, 0], s[who, 1]), np.where(home, s[who, 1], s[who, 0])
    x, names = design(e, own, other)
    split = np.quantile(who, .7)
    res = {}
    for label, m in (("first 70%", who <= split), ("last 30%", who > split), ("all", who >= 0)):
        res[label] = poisson_regression(x[m], e[m, 6], np.maximum(e[m, 5], 1e-3))
    print(f"{len(good)} matches, {int(e[:, 6].sum())} goals")
    print(f"{'':16s} {'first 70%':>16s} {'last 30%':>16s} {'all':>16s}   rate factor")
    for k, n in enumerate(names):
        print(f"{n:16s} " + " ".join(f"{res[a][0][k]:+8.3f} ±{res[a][1][k]:.3f}" for a in res) + f"   {np.exp(res['all'][0][k]):.2f}")
    b, m = res["first 70%"][0], who > split                       # does score state help on unseen matches?
    drop = np.array([not n.startswith("lead") for n in names])
    b0, _ = poisson_regression(x[~m][:, drop], e[~m, 6], np.maximum(e[~m, 5], 1e-3))
    ex, y = np.maximum(e[m, 5], 1e-3), e[m, 6]
    ll = lambda eta: float((y * (eta + np.log(ex)) - ex * np.exp(eta)).sum())
    print(f"unseen 30%: log likelihood gain from the score state {ll(x[m] @ b) - ll(x[m][:, drop] @ b0):+.1f}")
    (ROOT / "config/goal_rates.json").write_text(json.dumps({"names": names, "coef": res["all"][0].tolist(), "se": res["all"][1].tolist(), "matches": len(good)}, indent=1))


if __name__ == "__main__":
    main()
