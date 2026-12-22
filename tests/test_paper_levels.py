"""Fair price, position and cash rules of paper_levels.py, and the market choice of the recorder's `levels` mode."""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import paper_btc as B
import paper_levels as P
from rn1bot.recorder import level_rows

T0 = 1_000_000.0
G = T0 + np.arange(900.0)


def book(bb=.29, ba=.31, trades=(), lv=None, known=T0):
    t = np.arange(T0 - 10, T0 + 900, 30.0)
    return dict(bt=t, bb=np.full(len(t), bb), ba=np.full(len(t), ba), tr=list(trades), lv={k: (np.array([T0 - 10]), np.array([float(v)])) for k, v in (lv or {}).items()}, known=known)


def spot(f):
    t = T0 - 10 + np.arange(0, 920, .5)
    return t, np.array([f(x - T0) for x in t], float)


LOW, HIGH = dict(level=40_000.0, side="low"), dict(level=50_000.0, side="high")


def test_flat_price_gives_the_books_mid():
    f, v = P.fair(LOW, book(), spot(lambda t: 44_000), G)
    assert np.isnan(f[:15]).all() and np.allclose(f[60:], .30, atol=.002) and np.allclose(v[60:], .30)


def test_a_binance_move_shifts_the_fair_price_at_once_and_the_right_way():
    drop = spot(lambda t: 44_000 if t < 600 else 43_500)
    f, _ = P.fair(LOW, book(), drop, G)
    a = -P.NormalDist().inv_cdf(.15) / math.log(44 / 40)
    assert abs(f[605] - 2 * P.NormalDist().cdf(-a * math.log(43.5 / 40))) < .003 and f[605] > .33 and abs(f[602] - .30) < .003      # seen 3 s late
    assert P.fair(HIGH, book(), drop, G)[0][605] < .30


def test_touch_stops_quoting_and_values_yes_at_one():
    f, v = P.fair(LOW, book(), spot(lambda t: 41_000 if t < 500 else 39_990 if t < 510 else 41_000), G)
    assert np.isnan(f[504:]).all() and (v[504:] == 1).all() and v[400] == .30


def test_no_quote_before_a_full_book_or_without_spot_or_on_a_wide_book():
    assert np.isnan(P.fair(LOW, book(known=T0 + 300), spot(lambda t: 44_000), G)[0][:300]).all()
    assert np.isnan(P.fair(LOW, book(), (np.array([T0 - 100.0]), np.array([44_000.0])), G)[0]).all()
    assert np.isnan(P.fair(LOW, book(.2, .4), spot(lambda t: 44_000), G)[0]).all()


def run(trades, prm, cash=500.0, pos=None, win=None):
    ms = [dict(condition_id=c, twin=w, kind=k, end_ts=T0 + 1e6, slug=c, tick=.01) for c, w, k in (("d", "y", "month"), ("y", "d", "year"))]
    bk = {c: book(trades=[x[1:] for x in trades if x[0] == c]) for c in "dy"}
    st = {"cash": cash, "pos": pos or {}}
    fl, dn = B.simulate(ms, bk, {c: np.full(len(G), .30) for c in "dy"}, G, win or {}, st, prm, None)
    return fl, dn, st


def held(yes, no, cost, kind):
    return [yes, no, cost, kind, T0 + 1e6, "s"]


def test_twin_account_counts_both_markets_as_one_position():
    tr = [("y", T0 + 100, True, .20, 500)]                                   # a seller goes through every bid in the year market
    full = {"d": held(100.0, 0.0, 30.0, "month")}
    assert sum(x[5] for x in run(tr, P.ACCOUNTS["level_2c"], pos=dict(full))[0]) == 50
    assert run(tr, P.ACCOUNTS["level_2c_twin"], pos=dict(full))[0] == []


def test_cash_never_goes_below_zero_and_closing_needs_none():
    tr = [(c, T0 + 100 + i, True, .20, 500) for i in range(3) for c in "dy"]
    fl, _, st = run(tr, P.ACCOUNTS["level_2c"], cash=16.0)
    assert st["cash"] >= -.01 and sum(x[4] * x[5] for x in fl) <= 16.01
    fl, _, st = run([("d", T0 + 100, False, .40, 500)], P.ACCOUNTS["level_2c"], cash=0.0, pos={"d": held(50.0, 0.0, 15.0, "month")})
    assert [x[2] for x in fl] == [1] and abs(st["cash"] - .32 * 50) < 1.1 and st["pos"]["d"][0] == 0      # No bought and merged = Yes sold at 32c or more


def test_settlement_pays_the_winning_side():
    p = {"d": [10.0, 0.0, 3.0, "month", T0 - 500, "s"]}
    _, dn, st = run([], P.ACCOUNTS["level_2c"], pos=p, win={"d": 1.0})
    assert abs(st["cash"] - 510) < 1e-9 and dn[0][-1] == 7.0


def test_market_choice():
    mk = lambda q, **k: dict(question=q, endDate="2027-01-01T05:00:00Z", clobTokenIds='["1","2"]', conditionId="0x" + q, acceptingOrders=True, closed=False, outcomes='["Yes","No"]') | k
    ev = [dict(slug="what-price-will-bitcoin-hit-before-2027", markets=[mk("Will Bitcoin dip to $35,000 by December 31, 2026?"), mk("x", closed=True)]),
          dict(slug="what-price-will-ethereum-hit-december-21-27-2026", markets=[mk("Will Ethereum reach $1,600 December 21-27?")]),
          dict(slug="what-price-will-bitcoin-hit-on-december-22-2026", markets=[mk("Will Bitcoin reach $47,000 on December 22?")]),
          dict(slug="what-price-will-solana-hit-in-december-2026", markets=[mk("Will Solana reach $70 in December?")])]
    r = level_rows(ev, 1797900000.0)
    assert [(x["kind"], x["coin"], x["side"], x["level"]) for x in r] == [("year", "bitcoin", "low", 35000.0), ("week", "ethereum", "high", 1600.0), ("day", "bitcoin", "high", 47000.0),
                                                                         ("month", "solana", "high", 70.0)]
