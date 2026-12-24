import json, random, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cheap_accounts as A
from cheap_book import Fill

H, D, T0 = 3600, 86400, 20_000 * 86400


def put(a, t, cid="c", usd=10., p=.5, side=0, kind="main"):
    return A.buy(a, dict(cid=cid, side=side, kind=kind), Fill(usd / p, usd, .1), t)


def test_three_a_day_thirty_minutes_apart():
    a = A.new("Main")
    assert A.may_buy(a, "c", 0, T0, "main") == ""
    put(a, T0)
    assert A.may_buy(a, "c", 0, T0 + 1799, "main") == "30 minutes" and A.may_buy(a, "c", 1, T0 + 1, "main") == ""
    put(a, T0 + 1800); put(a, T0 + 3600)
    assert A.may_buy(a, "c", 0, T0 + 9000, "main") == "3 a day"
    assert A.may_buy(a, "c", 0, T0 + D, "main") == ""


def test_thirty_minutes_also_over_midnight():
    a = A.new("Main"); put(a, T0 - 60)
    assert A.may_buy(a, "c", 0, T0 + 60, "main") == "30 minutes"


def test_extra_signal_only_for_experiment():
    assert [n for n in A.ACCOUNTS if A.may_buy(A.new(n), "c", 0, T0, "extra") == ""] == ["Experiment"]


def test_stakes():
    assert [A.stake(A.new(n)) for n in A.ACCOUNTS] == [10, 10, 20, 10]
    a = A.new("Strong"); a["cash"] = 3000.; A.new_day(a, {}, T0)
    assert A.stake(a) == 60
    a["cash"] = 9000.
    assert A.stake(a) == 60                                              # value of the start of the day
    A.new_day(a, {}, T0 + 5 * H); assert A.stake(a) == 60
    A.new_day(a, {}, T0 + D); assert A.stake(a) == 100
    a = A.new("Main"); a["cash"] = 7.
    assert A.stake(a) < 7                                                # the fee must fit too


def test_stops_below_500_and_stays_stopped():
    a = A.new("Main"); a["cash"] = 499.; A.check_stop(a, {})
    assert A.may_buy(a, "c", 0, T0, "main") == "stopped"
    a["cash"] = 900.; A.check_stop(a, {})
    assert A.may_buy(a, "c", 0, T0, "main") == "stopped"


def test_partial_sale_then_payout():
    a = A.new("Main"); b = put(a, T0)                                    # 20 shares, $10 + 10c
    t = A.sell(a, b, Fill(5, 3., .02), T0 + D)
    assert t["pl"] == pytest.approx(3 - .02 - 10.1 / 4) and b["shares"] == 15 and len(a["bets"]) == 1
    t = A.payout(a, b, 1.0, T0 + 2 * D)
    assert t["pl"] == pytest.approx(15 - 10.1 * .75) and not a["bets"] and a["cash"] == pytest.approx(1000 - 10.1 + 2.98 + 15)
    b = put(a, T0); assert A.payout(a, b, 0.0, T0)["pl"] == pytest.approx(-10.1)


def test_value_uses_marks_for_each_side():
    a = A.new("Main"); put(a, T0); put(a, T0, side=1)
    assert A.value(a, {"c": .6}) == pytest.approx(1000 - 20.2 + 20 * .6 + 20 * .4)
    assert A.value(a, {}) == pytest.approx(1000 - 20.2 + 20)              # no price yet: what was paid


def test_books_balance_and_survive_saving():
    r = random.Random(1); a = A.new("Strong"); pl = 0.
    for i in range(500):
        t = T0 + i * H
        if a["bets"] and r.random() < .6:
            b = r.choice(a["bets"]); k = r.random()
            pl += (A.payout(a, b, float(r.random() < .5), t) if k < .3 else A.sell(a, b, Fill(b["shares"] * (1 if k < .7 else .4), b["shares"] * .2, .01), t))["pl"]
        else:
            put(a, t, cid=str(r.randrange(9)), usd=min(20., a["cash"] / 2), p=r.uniform(.05, .95))
        a = json.loads(json.dumps(a))
        assert a["cash"] + sum(b["cost"] for b in a["bets"]) - pl == pytest.approx(1000)
