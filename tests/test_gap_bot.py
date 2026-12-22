import json
import pytest
import gap_bot as B


def mk(q, end="2027-01-31T00:00:00Z", bid=.4, ask=.5, neg=False, rate=0.0, n=[0]):
    n[0] += 1
    return dict(question=q, clobTokenIds=json.dumps([f"t{n[0]}", f"n{n[0]}"]), outcomes='["Yes", "No"]', endDate=end, acceptingOrders=True, conditionId=f"0xC{n[0]}",
                bestBid=bid, bestAsk=ask, negRisk=neg, feesEnabled=True, feeSchedule={"exponent": 1, "rate": rate})


def sets(ms, neg=False, tags=()):
    return B.groups_of([dict(title="E", negRisk=neg, tags=[{"label": t} for t in tags], markets=ms)], 0)


def names(ms):
    M, G = sets(ms)
    return [(g["kind"], *((M[t]["q"], y) for t, y in g["legs"])) for g in G]


def test_date_pair_buys_later_yes_and_earlier_no():
    a, b = mk("Will X resign by March 31?", "2027-03-31T00:00:00Z"), mk("Will X resign by January 31?", "2027-01-31T00:00:00Z")
    assert names([a, b]) == [("date", (a["question"], True), (b["question"], False))]
    assert names([mk("Will X not resign by March 31?", "2027-03-31T00:00:00Z"), b]) == []
    assert B.date_key("X before March 1, 2027?", 2027)[1] == (2027, 3, 0) and B.date_key("X by March 1, 2027?", 2026)[1] == (2027, 3, 1)


@pytest.mark.parametrize("easy, hard", [("Will SPY hit (HIGH) $700 in May?", "Will SPY hit (HIGH) $710 in May?"), ("Will SPY hit (LOW) $700 in May?", "Will SPY hit (LOW) $690 in May?"),
                                        ("Foo FDV above $900M?", "Foo FDV above $1B?"), ("Will they win 5 or more seats?", "Will they win 6 or more seats?")])
def test_number_pair_knows_the_harder_one(easy, hard):
    a, b = mk(easy), mk(hard)
    for x in ([a, b], [b, a]):
        assert names(x) == [("number", (easy, True), (hard, False))]


@pytest.mark.parametrize("a, b", [("Will BTC be above $90k on May 3?", "Will BTC be above $90k on May 4?"), ("BTC above $90k at 4 PM?", "BTC above $90k at 5 PM?"),
                                  ("Will BTC reach $90k by 2026?", "Will BTC reach $90k by 2027?"), ("Will it be between 5 and 6 or more?", "Will it be between 5 and 7 or more?"), ("Will Team 1 win?", "Will Team 2 win?")])
def test_no_pair_when_the_number_is_not_a_level(a, b):
    assert [x for x in names([mk(a), mk(b)]) if x[0] == "number"] == []


def test_exclusive_needs_negrisk_and_no_sports():
    ms = [mk(f"Who {i}?", neg=True) for i in range(3)]
    assert [g["kind"] for g in sets(ms, True)[1]] == ["exclusive"]
    assert sets(ms, False)[1] == [] and sets(ms, True, ["Sports"])[1] == []


def engine(kind="exclusive", n=3, rate=0.0, end=86400.0):
    e = B.Engine()
    M = {f"t{i}": dict(tok=f"t{i}", cid=f"c{i}", q="q", end=end, rate=rate) for i in range(n)}
    legs = [(t, False) for t in M] if kind == "exclusive" else [("t0", True), ("t1", False)]
    e.watch(M, [dict(kind=kind, name="N", legs=legs, end=end)])
    return e


def books(e, ts, bids, size=100.0, ask=.99):
    for i, b in enumerate(bids):
        e.full(ts, f"t{i}", [(b, size)], [(ask, size)])


def total(a):
    return a["cash"] + sum(h["cost"] for h in a["held"])


def test_exclusive_gap_is_bought_and_converted():
    e = engine()
    books(e, 10, [.40, .40, .30])                             # No costs .6 + .6 + .7 = 1.9 and pays 2
    e.step(20)
    for a in e.acc.values():
        assert [h["sets"] for h in a["held"]] == [100] and a["cash"] == pytest.approx(500 - 190)
    e.settle(20 + B.CONVERT + 1, {})
    for a in e.acc.values():
        assert a["cash"] == pytest.approx(510) and a["closed"] == pytest.approx(10) and not a["held"]


def test_no_trade_after_fees_or_with_half_a_pair():
    e = engine(rate=.07)
    books(e, 10, [.40, .40, .30])                             # fees .07 * (.24 + .24 + .21) = .048, gain .052: still a gap
    assert e.open
    e = engine(rate=.2)
    books(e, 10, [.40, .40, .30])
    assert not e.open
    e = engine("number", 2)
    e.full(10, "t0", [(.01, 100)], [(.02, 100)])
    assert not e.open                                         # the second book is unknown


@pytest.mark.parametrize("empty", [True, False])
def test_an_answer_without_bids_stays_out(empty):
    e = engine()
    if empty:
        e.full(1, "t2", [], [(.01, 5)])
    books(e, 10, [.55, .55])                                  # two No for .90 pay 1
    e.step(20)
    assert {h["pay"] for a in e.acc.values() for h in a["held"]} == {1}


def test_reaction_time_decides():
    e = engine()
    books(e, 10, [.40, .40, .30])
    e.change(10.2, "t0", 0, .40, 0, .30, .99)                 # the offer is gone after 0.2 s and stays gone
    e.change(10.2, "t1", 0, .40, 0, .30, .99)
    e.change(10.2, "t2", 0, .30, 0, .20, .99)
    e.step(30)
    assert e.acc["ms50"]["n"] == {"bought": 1} and e.acc["ms300"]["n"] == e.acc["ms800"]["n"] == {"missed": 1}
    assert e.acc["ms300"]["cash"] == e.acc["ms800"]["cash"] == pytest.approx(500)
    assert e.gaps[0][4] == pytest.approx(.2) and not e.open


def test_one_leg_gone_is_undone_with_the_real_loss():
    e = engine("number", 2)
    e.full(10, "t0", [(.38, 100)], [(.40, 100)])
    e.full(10, "t1", [(.50, 100)], [(.55, 100)])              # Yes .40 + No .50 = .90
    e.change(10.01, "t1", 0, .50, 0, .30, .55)                # No now costs .70: 1.10 is too much
    e.step(30)
    for a in e.acc.values():
        assert a["n"] == {"undone": 1} and a["closed"] == pytest.approx(-2) and a["cash"] == pytest.approx(498) and not a["held"]


def test_one_leg_late_is_completed_when_it_still_pays():
    e = engine("number", 2)
    e.full(10, "t0", [(.38, 100)], [(.40, 100)])
    e.full(10, "t1", [(.50, 100)], [(.55, 100)])
    e.change(10.01, "t1", 0, .45, 100, .50, .55)
    e.change(10.01, "t1", 0, .50, 0, .45, .55)                # No .55: the set costs .95
    e.step(30)
    for a in e.acc.values():
        assert a["n"] == {"repaired": 1} and a["held"][0]["cost"] == pytest.approx(95) and total(a) == pytest.approx(500)


def test_partial_fill_keeps_the_full_sets():
    e = engine("number", 2)
    e.full(10, "t0", [(.38, 100)], [(.40, 100)])
    e.full(10, "t1", [(.50, 100)], [(.55, 100)])
    e.change(10.01, "t1", 0, .50, 60, .50, .55)
    e.step(30)
    a = e.acc["ms50"]
    assert a["held"][0]["sets"] == 60 and a["closed"] == pytest.approx(-40 * .02) and total(a) + 40 * .02 == pytest.approx(500)


def test_held_pair_gets_the_real_result():
    e = engine("date", 2)
    e.full(10, "t0", [(.38, 100)], [(.40, 100)])
    e.full(10, "t1", [(.50, 100)], [(.55, 100)])
    e.step(20)
    e.settle(1e6, {"c0": 1.0})
    assert e.acc["ms50"]["held"]
    e.settle(1e6, {"c0": 1.0, "c1": 0.0})                     # yes later, not earlier: both legs pay
    assert e.acc["ms50"]["cash"] == pytest.approx(500 - 90 + 200)


def test_far_away_date_is_no_trade():
    e = engine("date", 2, end=2000 * 86400)
    e.full(10, "t0", [(.38, 100)], [(.45, 100)])
    e.full(10, "t1", [(.50, 100)], [(.55, 100)])              # 5% in five years
    assert e.open and not e.todo


def test_lost_connection_forgets_books():
    e = engine()
    books(e, 10, [.40, .40, .30])
    e.lost(["t0"])
    assert not e.open
    e.step(30)                                                # nothing fills on an unknown book; the other two legs are sold again
    assert all(not a["held"] for a in e.acc.values())


def test_save_and_reload(tmp_path):
    e = engine()
    books(e, 10, [.40, .40, .30])
    e.step(20)
    B.save(tmp_path, e, {"t": 3600.0, "last": 0.0, "markets": 3, "sets": 1})
    s = json.loads((tmp_path / "state.json").read_text())
    assert s["meta"]["watched_h"] == 1 and s["acc"]["ms50"]["held"][0]["sets"] == 100
    r = B.Engine(s["acc"])
    r.settle(1e6, {})
    assert r.acc["ms50"]["cash"] == pytest.approx(510)
    assert "| 50 ms | 1 |" in (tmp_path / "SCORECARD.md").read_text()
