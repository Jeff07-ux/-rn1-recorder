"""Informed-wallet pull (research, 2026-12-20; see data/state/wallets_1220 and PROGRESS.md).

Polymarket's public trade tape (Data API /v2/trades, taker rows) names the wallet behind each trade. A wallet whose
taker trades keep winning 30 minutes later is "informed". After such a wallet trades in a market, the side of our
quotes that its trade points against may only pair off for a while; the other side keeps quoting
(mmsim.PULL_BID / PULL_ASK). Labels for an hour use only trades whose 30-minute follow-up lies before that hour, so a
replay or a forward paper account never sees the future.

Read-only: the tape is public, no key is used, and nothing here places orders.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

from .http import DATA_API, Http

KEEP = ("proxy_wallet", "side", "token_id", "size", "price", "timestamp", "outcome_index")
LABEL_DAYS = 7          # labels use the trades of the last 7 days before the hour
MIN_USD = 5.0           # smaller trades are ignored (noise, dust)
MIN_N, MIN_C, MIN_T = 5, 2.0, 2.0   # informed: 5+ trades, mean mark-out >= 2c, t-stat >= 2
MARKOUT_S, MARKOUT_MAX_S = 1800, 86400


def prepare(tr: pd.DataFrame) -> pd.DataFrame:
    """Typed tape sorted by market and time, with p0 (price of the market's first outcome) and long0 (the taker
    bet on the first outcome: bought it, or sold the second)."""
    if tr.empty:
        return pd.DataFrame(columns=["cid", "proxy_wallet", "timestamp", "p0", "long0", "usd"])
    tr = tr.dropna(subset=["price", "size", "timestamp"]).copy()
    tr["timestamp"] = tr.timestamp.astype(np.int64)
    tr["usd"] = tr.price * tr["size"]
    tr = tr[tr.usd >= MIN_USD]
    oi = tr.outcome_index.fillna(0).astype(int)
    tr["p0"] = np.where(oi == 0, tr.price, 1 - tr.price)
    tr["long0"] = ((tr.side == "BUY") & (oi == 0)) | ((tr.side == "SELL") & (oi == 1))
    return tr.sort_values(["cid", "timestamp"]).reset_index(drop=True)


def fetch_tape(cids, start: int, end: int, workers: int = 6, http: Http | None = None) -> pd.DataFrame:
    """Taker trades of these markets (condition ids) with start <= timestamp < end (unix seconds)."""
    http = http or Http()

    def one(cid: str) -> list:
        rows = []
        try:
            for page in http.paginate(DATA_API + "/v2/trades", {"condition_id": cid, "limit": 500}, "trades",
                                      max_pages=80, stop=lambda r: bool(r) and max(x["timestamp"] for x in r) < start):
                rows += [dict({k: x.get(k) for k in KEEP}, cid=cid) for x in page if start <= x["timestamp"] < end]
        except Exception as e:  # noqa: BLE001 - one market missing only weakens the labels
            print(f"wallets: tape of {cid} failed: {e}", flush=True)
        return rows

    out: list = []
    with ThreadPoolExecutor(workers) as ex:
        for r in ex.map(one, sorted(set(cids))):
            out += r
    return prepare(pd.DataFrame(out))


def informed(tr: pd.DataFrame, cut: int, days: int = LABEL_DAYS) -> set:
    """Wallets labeled informed from the trades of the `days` days before `cut`. Mark-out of a trade = move of the
    first-outcome price in the taker's favour, in cents, to the first trade of the same market at least 30 minutes
    later (within 24 h); both trades must lie before `cut`."""
    h = tr[(tr.timestamp >= cut - days * 86400) & (tr.timestamp < cut)]
    if h.empty:
        return set()
    ts, p0, cid = h.timestamp.to_numpy(), h.p0.to_numpy(), h.cid.to_numpy()
    fut = np.full(len(h), np.nan)
    bounds = np.flatnonzero(np.r_[True, cid[1:] != cid[:-1], True])   # rows are sorted by market, then time
    for a, b in zip(bounds[:-1], bounds[1:]):
        t = ts[a:b]
        j = np.searchsorted(t, t + MARKOUT_S, side="left")
        ok = j < len(t)
        jj = np.where(ok, j, 0)
        ok &= (t[jj] - t) <= MARKOUT_MAX_S
        fut[a:b][ok] = p0[a:b][jj[ok]]
    mo = np.where(h.long0.to_numpy(), fut - p0, p0 - fut) * 100
    d = pd.DataFrame({"w": h.proxy_wallet.to_numpy(), "mo": mo}).dropna()
    g = d.groupby("w").mo.agg(["size", "mean", "std"])
    g = g[g["size"] >= MIN_N]
    t_stat = g["mean"] / (g["std"] / np.sqrt(g["size"]))
    return set(g.index[(g["mean"] >= MIN_C) & (t_stat >= MIN_T)])


def side_windows(tr: pd.DataFrame, wallets: set, first_of: dict, t0: int, t1: int, delay: int = 15,
                 hold: int = 600) -> tuple[dict, dict]:
    """Pull windows (ms) per first token for the informed trades that act on [t0, t1) (unix seconds): a trade at s
    blocks [s + delay, s + delay + hold]. A trade long the first outcome blocks our ask (it buys NO, which loses if
    the price rises); a short one blocks our bid. Returns (bid, ask) dicts of (starts, ends) arrays."""
    h = tr[(tr.timestamp >= t0 - delay - hold) & (tr.timestamp < t1) & tr.proxy_wallet.isin(wallets)
           & tr.cid.isin(first_of)]
    bid: dict = {}
    ask: dict = {}
    for cid, s, up in zip(h.cid, h.timestamp, h.long0):
        a = (int(s) + delay) * 1000
        (ask if up else bid).setdefault(first_of[cid], []).append([a, a + hold * 1000])
    return {k: _merge(v) for k, v in bid.items()}, {k: _merge(v) for k, v in ask.items()}


def _merge(w: list) -> tuple:
    m: list = []
    for s, e in sorted(w):
        if m and s <= m[-1][1]:
            m[-1][1] = max(m[-1][1], e)
        else:
            m.append([s, e])
    return np.array([a for a, _ in m], dtype=np.int64), np.array([b for _, b in m], dtype=np.int64)


_MO: dict = {}


def toxicity(tr: pd.DataFrame, cut: int, days: int = LABEL_DAYS, min_n: int = 20, horizon: int = MARKOUT_S) -> pd.Series:
    """Per market (condition id): usd-weighted mean taker mark-out in cents at `horizon`, over the taker trades of the
    `days` days before `cut` whose follow-up trade also lies before `cut`; markets with fewer than min_n such trades
    are left out. Positive = takers win there (makers lose)."""
    key = (id(tr), len(tr), horizon)
    if key not in _MO:                                # mark-outs of the whole tape, computed once per tape
        ts, p0, cid = tr.timestamp.to_numpy(), tr.p0.to_numpy(), tr.cid.to_numpy()
        fut, tf = np.full(len(tr), np.nan), np.full(len(tr), np.iinfo(np.int64).max)
        bounds = np.flatnonzero(np.r_[True, cid[1:] != cid[:-1], True])
        for a, b in zip(bounds[:-1], bounds[1:]):
            t = ts[a:b]
            j = np.searchsorted(t, t + horizon, side="left")
            ok = j < len(t)
            jj = np.where(ok, j, 0)
            ok &= (t[jj] - t) <= MARKOUT_MAX_S
            fut[a:b][ok] = p0[a:b][jj[ok]]
            tf[a:b][ok] = t[jj[ok]]
        _MO.clear()
        _MO[key] = (np.where(tr.long0.to_numpy(), fut - p0, p0 - fut) * 100, tf)
    mo, tf = _MO[key]
    ts = tr.timestamp.to_numpy()
    k = (ts >= cut - days * 86400) & (tf < cut) & ~np.isnan(mo)
    d = pd.DataFrame({"cid": tr.cid.to_numpy()[k], "x": mo[k] * tr.usd.to_numpy()[k], "usd": tr.usd.to_numpy()[k]})
    g = d.groupby("cid").agg(x=("x", "sum"), usd=("usd", "sum"), n=("x", "size"))
    g = g[g.n >= min_n]
    return g.x / g.usd
