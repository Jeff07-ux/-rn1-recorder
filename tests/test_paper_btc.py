"""Fill, cash and settlement rules of paper_btc.py on small hand-made books."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import paper_btc as B

T0 = 1_000_000.0
PRM = dict(edge=.02, delay=.5)


def run(trades, levels=None, f=.50, bb=.47, ba=.53, secs=60, win=None, end=1e4, cash=500.0, f_path=None, prm=PRM, mv=0.0):
    g = np.arange(T0, T0 + secs, B.STEP)
    m = dict(condition_id="c", kind="1h", end_ts=T0 + end, slug="s", tick=.01)
    lv = {k: (np.array([T0 - 5]), np.array([float(v)])) for k, v in (levels or {}).items()}
    book = dict(bt=np.array([T0 - 5, T0 + 30]), bb=np.array([bb, bb]), ba=np.array([ba, ba]), lv=lv, tr=[(T0 + t, s, p, q) for t, s, p, q in trades])
    st = {"cash": cash, "pos": {}}
    F = {"c": np.full(len(g), f) if f_path is None else f_path(g - T0)}
    fills, done = B.simulate([m], {"c": book}, F, g, win or {}, st, prm, {"c": np.full(len(g), mv)})
    return fills, done, st


def test_waits_for_the_queue_ahead():
    assert run([(5, True, .48, 100)], {(0, .48): 100})[0] == []              # exactly the queue: nothing left for us
    f = run([(5, True, .48, 112)], {(0, .48): 100})[0]
    assert [(x[2], x[4], x[5]) for x in f] == [(0, .48, 12)]


def test_trade_through_our_price_fills_at_our_price():
    f = run([(5, True, .46, 50)], {(0, .48): 1000})[0]
    assert [(x[4], x[5]) for x in f] == [(.48, 20)]


def test_no_fill_before_the_order_arrives():
    assert run([(.3, True, .40, 500)])[0] == []


def test_old_price_can_be_hit_until_the_cancel_lands():
    drop = lambda t: np.where(t < 10, .50, .30)                              # fair price falls at t = 10
    late = run([(10.4, True, .48, 500)], f_path=drop)[0]
    assert len(late) == 1 and late[0][4] == .48 and late[0][7] == pytest.approx(.30)
    assert not [x for x in run([(10.6, True, .48, 500)], f_path=drop)[0] if x[4] == .48]


def test_pair_is_merged_for_one_dollar():
    f, _, st = run([(5, True, .40, 500), (6, False, .60, 500)])
    assert {x[2] for x in f} == {0, 1}
    assert st["cash"] == pytest.approx(500 + 20 * (1 - .48 - .48)) and st["pos"]["c"][:2] == [0, 0]


def test_unpaired_and_cash_limits():
    many = [(t, True, .40, 500) for t in range(3, 55, 2)]
    _, _, st = run(many)
    assert st["pos"]["c"][0] == B.MAX_NET
    assert run(many, cash=15.0)[2]["cash"] >= 0


def test_never_crosses_the_book():
    f = run([(5, True, .10, 500)], f=.70)[0]                                 # fair far above the ask: join below the ask, do not take
    assert f[0][4] == pytest.approx(.52)


@pytest.mark.parametrize("won,cash", [(1.0, 500 + 20 * .52), (0.0, 500 - 20 * .48)])
def test_settlement(won, cash):
    path = lambda t: np.where(t < 8, .50, np.nan)
    _, done, st = run([(5, True, .40, 20)], secs=300, end=10, win={"c": won}, f_path=path)
    assert st["cash"] == pytest.approx(cash) and not st["pos"] and done[0][5] == pytest.approx(cash - 500)


class FakePrices:
    def __init__(self, start, now):
        self.start, self.now = start, now

    def avg(self, a, b):
        return np.full(np.shape(b), self.now) if np.ndim(b) else self.start

    def live(self, t):
        return np.full(len(t), self.now)

    def var(self, t, left):
        return np.full(len(t), (1e-4) ** 2)


def test_fair_price():
    m = dict(kind="5m", twap=True, end_ts=T0 + 300)
    t = np.array([T0 - 10, T0 + 150, T0 + 285, T0 + 298])
    up, flat = B.fair(FakePrices(100.0, 100.1), m, t), B.fair(FakePrices(100.0, 100.0), m, t)
    assert np.isnan(up[0]) and np.isnan(up[3])                               # not before the start, not in the last seconds
    assert flat[1] == pytest.approx(.5, abs=1e-6) and .5 < up[1] < up[2] > .99


def test_distance_grows_with_the_typical_move():
    f = run([(5, True, .30, 500)], prm=PRM | dict(edge=.01, move=1.0), mv=.04 / .5 ** .5)[0]      # 1c + 4c during the delay
    assert f[0][4] == pytest.approx(.45)


def test_pull_stops_the_side_that_is_being_hit():
    drop = lambda t: np.where(t < 10, .50, .47)
    hit = [(12, True, .30, 500)]
    assert run(hit, f_path=drop)[0] and not run(hit, f_path=drop, prm=PRM | dict(pull=.01))[0]


def test_inventory_moves_the_quotes():
    f = run([(5, True, .30, 500), (10, True, .30, 500)], prm=PRM | dict(skew=.01))[0]
    assert [x[4] for x in f] == pytest.approx([.48, .47])                    # 20 shares held: buys 1c lower


def test_blend_uses_the_market_price():
    assert run([(5, True, .30, 500)], bb=.55, ba=.57, prm=PRM | dict(blend=.5))[0][0][4] == pytest.approx(.51)


def test_prediction_learns_only_from_the_past():
    rng = np.random.default_rng(1)
    t = T0 + B.FINE * np.arange(12000)
    x = rng.normal(size=len(t))
    r = np.zeros(len(t)); r[10:] = 1e-4 * x[:-10]                            # x moves the price 1 s later
    P = type("P", (), {"live": lambda self, q: np.exp(np.interp(q, t, r))})()
    X = np.column_stack([np.ones(len(t)), x])
    full, cut = B.predict(P, X, t, {}), B.predict(P, X[:9000], t[:9000], {})
    assert np.all(full[:3000] == 0) and np.corrcoef(full[6000:-20], x[6000:-20])[0, 1] > .95
    assert np.allclose(full[:9000], cut)                                     # later data does not change earlier predictions
