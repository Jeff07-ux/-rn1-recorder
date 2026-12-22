"""Rules of the twin-market paper account on hand-made books."""
import json

import numpy as np

import paper_twins as T

T0 = 1_797_915_600.0
END = T0 + 9 * 86400


def mk(cid, kind="month", level=40000.0, end=END, side="low", coin="bitcoin"):
    return dict(condition_id=cid, kind=kind, level=level, end_ts=end, side=side, coin=coin, event_slug="e", fee_schedule={"rate": .01})


def book(rows, size=100.0):
    """rows: (time, bid, ask); `size` shares at every price."""
    t, b, a = (np.array(x, float) for x in zip(*rows))
    return dict(bt=t, bb=b, ba=a, known=t[0], tr=[], lv={(s, round(float(p), 4)): (np.array([t[0]]), np.array([size])) for s, v in ((0, b), (1, a)) for p in v})


def play(a, b, st=None, res=None, size=100.0):
    st = st or {"cash": 500.0, "pos": {}}
    d = dict(key="2026122215", ms=[mk("a"), mk("b", "year")], books={"a": book(a, size), "b": book(b, size)}, spot={}, span=(T0, T0 + 200))
    r = T.play(d, st, res or {}, {}, 0.0)
    return r, st


FLAT = [(T0 - 10, .20, .21)]


def test_only_markets_that_must_end_the_same_way_are_twins():
    f = lambda *m: {(x["condition_id"], y["condition_id"]) for x, y in T.twins(list(m), T0)}
    assert f(mk("a"), mk("b", "year")) == {("a", "b"), ("b", "a")}
    assert not f(mk("a"), mk("b", level=35000.0)) and not f(mk("a"), mk("b", side="high")) and not f(mk("a"), mk("b", coin="ethereum"))
    assert not f(mk("a"), mk("b", end=END - 86400))
    assert not f(mk("a", "day"), mk("b", "week"))                                  # the day has not started yet
    e = T0 + 3600
    assert f(mk("a", "day", end=e), mk("b", "week", end=e))


def test_buys_yes_and_no_and_gets_one_dollar():
    r, st = play([(T0 - 10, .22, .23)], FLAT, {"cash": 100.0, "pos": {}})          # Yes b at .21 + No a at .78 = .99
    assert r[0][2] == 1 and st["pos"]["b|a"][0] == 100
    cost = 100 * (.99 + .01 * (.21 * .79 + .22 * .78))
    assert abs(st["cash"] - (100 - cost)) < 1e-9
    for yes in (0.0, 1.0):
        s, row = json.loads(json.dumps(st)), []
        got = T.settle(s, {"a": (yes, T0 + 300), "b": (yes, T0 + 300)}, T0 + 400, row)
        assert abs(got - (100 - cost)) < 1e-9 and abs(s["cash"] - (200 - cost)) < 1e-9 and not s["pos"] and row
    assert T.settle(st, {"a": (1.0, T0 + 300)}, T0 + 400, []) == 0 and st["pos"]    # waits until both are settled


def test_no_trade_when_fees_eat_the_gap():
    r, st = play([(T0 - 10, .216, .22)], FLAT)                                     # .21 + .784 = .994 before fees
    assert r[0][2:6] == [0, 0, 0, 0] and st["cash"] == 500


def test_one_side_moves_away_and_the_second_try_completes_the_pair():
    r, st = play([(T0 - 10, .20, .23), (T0 + 50, .22, .23)], [(T0 - 10, .20, .21), (T0 + 50.3, .20, .212)])
    assert [x[2] for x in r[1]][0] == "buy (second try)" and r[0][5] >= 1 and st["pos"]["b|a"][0] >= 100


def test_one_side_gone_is_undone_at_a_loss():
    r, st = play([(T0 - 10, .20, .23), (T0 + 50, .22, .23)], [(T0 - 10, .20, .21), (T0 + 50.3, .20, .26)])
    assert [x[2] for x in r[1]] == ["undone buy"] and not st["pos"] and st["cash"] < 500
    assert abs(st["cash"] - 500 - r[0][8]) < 1e-9 and r[0][6] == r[0][8]


def test_sells_above_cost_only_and_frees_the_money():
    pos = lambda c: {"cash": 0.0, "pos": {"b|a": [50.0, 50 * c]}, "info": {"b|a": ["bitcoin", "low", 40000.0]}}
    r, st = play([(T0 - 10, .20, .205)], [(T0 - 10, .206, .21)], pos(.994))        # bids .206 + .795 = 1.001
    assert r[0][3] == 1 and "b|a" not in st["pos"] and st["cash"] > 49.7
    r, st = play([(T0 - 10, .20, .205)], [(T0 - 10, .206, .21)], pos(.999))
    assert r[0][3] == 0 and st["pos"]["b|a"][0] == 50


def test_same_offer_counts_once_in_30_seconds_and_size_is_what_is_shown():
    r, st = play([(T0 - 10, .22, .23)], FLAT, size=7.0)
    assert {x[8] for x in r[1]} == {7.0} and 6 <= r[0][2] <= 7                     # 193 s / 30 s
    assert play([(T0 - 10, .22, .23)], FLAT, size=4.0)[0][0][2] == 0


def test_settles_after_the_recording_has_ended(tmp_path, monkeypatch):
    d = tmp_path / T.NAME
    d.mkdir()
    (d / "state.json").write_text(json.dumps({"hour": "2026122902", "st": {"cash": 1.0, "pos": {"b|a": [10.0, 9.9]}, "info": {}}, "last": {}, "event": {"a": "e", "b": "e"}}))
    monkeypatch.setattr(T.K, "results", lambda http, slugs: {"a": (0.0, 5.0), "b": (0.0, 5.0)})
    T.settle_only(tmp_path, None, 10.0)
    s = json.loads((d / "state.json").read_text())
    assert s["st"]["cash"] == 11.0 and not s["st"]["pos"] and "+0.10" in (d / "SCORECARD.md").read_text()
    T.settle_only(tmp_path, None, 20.0)
    assert len((d / "ledger.csv").read_text().splitlines()) == 2
