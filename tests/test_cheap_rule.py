import json, math, sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cheap_rule as R

CASES = json.loads((Path(__file__).parent / "cheap_replay.json").read_text())
H, D = 3600, 86400


@pytest.mark.parametrize("c", CASES)
def test_same_fair_price_and_gap_as_the_replay(c):
    K, dip, T, v = (np.array(c[k], float) for k in ("K", "dip", "T", "v"))
    vh = R.fit(c["S"], K, dip, T, v)[c["own"]]
    assert vh == pytest.approx(c["vh"], rel=1e-6)
    f = float(R.fair(c["S"], K[c["own"]], vh, c["left"]))
    assert R.gap(c["side"], f, c["usual"], c["price"]) == pytest.approx(c["gap"], abs=1e-6)
    assert R.move(c["ty"], c["side"], c["S"], c["S15"]) == pytest.approx(c["m15"], abs=1e-6)


def test_volatility_and_price_are_inverse():
    v = R.implied_vol(100.0, np.array([80.0, 130.0]), np.array([.2, .35]), 30 * D)
    assert R.fair(100.0, np.array([80.0, 130.0]), v, 30 * D) == pytest.approx([.2, .35], abs=1e-4)


def test_fit_needs_ten_levels():
    K = np.linspace(110, 150, 10); o = np.zeros(10); T = np.full(10, 20. * D); v = np.full(10, .5)
    assert R.fit(100., K[:9], o[:9], T[:9], v[:9]) is None
    assert R.fit(100., K, o, T, v) == pytest.approx(v, rel=1e-3)


@pytest.mark.parametrize("side", [0, 1])
@pytest.mark.parametrize("usual", [-.03, 0., .03])
def test_highest_price_leaves_exactly_the_edge(side, usual):
    assert R.gap(side, .4, usual, R.max_pay(side, .4, usual, .02)) == pytest.approx(.02)


def test_usual_gap():
    now = 100 * D
    r = [(now - i * 1800, .01 * (i % 3)) for i in range(1, 12)]
    assert R.usual_gap(r, now) is None                                  # 11 readings
    assert R.usual_gap(r + [(now - 12 * 1800, .01)], now) == pytest.approx(.01)
    assert R.usual_gap([(t - 2 * D, g) for t, g in r * 3], now) is None  # too old


def test_move_counts_in_our_direction():
    up = 1e4 * math.log(1.01)
    assert R.move("reach", 0, 101, 100) == pytest.approx(up) and R.move("dip", 1, 101, 100) == pytest.approx(up)
    assert R.move("reach", 1, 101, 100) == pytest.approx(-up) and R.move("dip", 0, 101, 100) == pytest.approx(-up)


def test_sell_after_24_hours():
    assert R.next_step("24h", 0, 0, 24 * H - 1, .1)[0] == "wait"
    assert R.next_step("24h", 0, 0, 24 * H, .1)[0] == "sell"


def test_smart_exit():
    assert R.next_step("smart", 0, 0, 23 * H, -.1) == ("wait", 0)
    assert R.next_step("smart", 0, 0, 24 * H, 0.) == ("keep", 1)
    assert R.next_step("smart", 0, 1, 30 * H, -.1) == ("wait", 1)         # only one look every 24 hours
    assert R.next_step("smart", 0, 1, 48 * H, -.001)[0] == "sell"
    assert R.next_step("smart", 0, 0, 24 * H, None)[0] == "sell"
    assert R.next_step("smart", 0, 4, 119 * H, -1)[0] == "wait"
    assert R.next_step("smart", 0, 4, 120 * H, 1.)[0] == "sell"
    assert R.next_step("smart", 0, 0, 50 * H, .01) == ("keep", 2)         # after a stop: one look, not two
