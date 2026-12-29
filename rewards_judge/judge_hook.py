"""Adds the reward with Polymarket's published competition number to the unchanged replay. others' score = number x daily pool; number zero or missing: strict = no reward, soft = our middle estimate"""
import os
from pathlib import Path
import numpy as np, pandas as pd
import rn1bot.mmsim as mm, rn1bot.paper_rewards as pr
def go(start=None):
    c = pd.read_parquet(Path(os.environ["JUDGE_HOME"]) / "comp/comp.parquet"); code, names = pd.factorize(c.token); b = np.r_[np.flatnonzero(np.r_[True, code[1:] != code[:-1]]), len(code)]; at = {n: (b[i], b[i + 1]) for i, n in enumerate(names)}; T, N, R = c.t.to_numpy(), c.comp.to_numpy(), c.rate.to_numpy(); S, now = {}, [None]
    def acc(tid, ms, per_min, us, cen, pes):
        r = S.setdefault((*now[0], tid), np.zeros(9)); t = ms / 1000; k = at.get(tid); n = q = 0.
        if k:
            i = k[0] + np.searchsorted(T[k[0]:k[1]], t, "right") - 1
            if i >= k[0] and t - T[i] < 3 * 3600 and N[i] > 0: n = N[i]; q = n * R[i]
        mid = per_min * us / (us + cen); pub = per_min * us / (us + q) if n > 0 else 0.; r += (1, mid, per_min * us / (us + pes), pub, pub if n > 0 else mid, n > 0, cen if n > 0 else 0., q, per_min * us / (us + max(q, cen)) if n > 0 else 0.)
    old = pr.step
    def step(rec, root, key, state, d=pr.PAPER_DIR, **k): now[0] = ("all" if Path(d) == pr.PAPER_DIR else "bank", Path(root).parent.name, key); return old(rec, root, key, state, d, **k)
    def step_any(rec, root, key, state, *a, **k): return step(rec, root, key, state, *a, **k)
    mm.ACC, pr.step = acc, step_any; pr.run(do_fetch=False, start_after=start)
    d = pd.DataFrame([(*k, *v) for k, v in S.items()], columns=["account", "run", "hour", "token", "min", "mid", "pes", "strict", "soft", "known", "cen_q", "pub_q", "cautious"]); f = pr.PAPER_DIR / "published"; f.mkdir(exist_ok=True); d.to_parquet(f / f"{len(list(f.glob('*.parquet'))):05d}.parquet")
