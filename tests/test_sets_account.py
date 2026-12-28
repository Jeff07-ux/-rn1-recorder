import json, sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]
import sets_account as A
import sets_rule as R
from test_sets_rule import DAY, day_markets

LIVE_STOPPED = frozenset(A.STOPPED)


@pytest.fixture(autouse=True)
def all_accounts_run(monkeypatch):                          # the rules of C and D are still tested
    monkeypatch.setattr(A, "STOPPED", set())


END = 1_000_000.
KEYS = ("r", "a", "b")                                       # between 40 and 42, above 40, above 42


def markets(rate=.01):
    m = lambda i, k, lo, hi: dict(id=i, toks=[i + "y", i + "n"], coin="bitcoin", kind=k, lo=lo, hi=hi, end=END, rate=rate, question=i)
    return [m("r", "range", 40000., 42000.), m("a", "above", 40000., None), m("b", "above", 42000., None)]


def engine(rate=.01, only="A", t0=END - 40000, **kw):
    e = A.Engine(seed=1, **kw)
    e.now, e.sec = t0, int(t0)
    e.watch(markets(rate), [s for s in R.build(markets(rate)) if s["y"] == 0])
    e.acc = {n: a for n, a in e.acc.items() if n in only}
    return e


def offer(e, i, y, p, size, bid=None):
    """One offer for outcome y at p, and buyers of outcome y at bid."""
    ask, b = [(p, size)] if p else [], [(bid, size)] if bid else []
    e.books[i].full(b, ask) if y == 0 else e.books[i].full([(round(1 - q, 9), s) for q, s in ask], [(round(1 - q, 9), s) for q, s in b])


def cheap_trades(e, t, p=(.30, .28, .40)):                   # range Yes, above 40 No, above 42 Yes: 98c together
    for (i, y), v in zip([("r", 0), ("a", 1), ("b", 0)], p):
        e.trade(t, i, y, v)
    e.step(t + 1)


def run(e, a, b):
    for t in range(int(a), int(b) + 1):
        e.step(t)


def balance(e, n="A"):
    a = e.acc[n]
    return a["cash"] + sum(sum(x["cost"]) - x["back"] for x in a["sets"]) - a["done"]


T = END - 30000


def test_full_set_is_bought_one_second_after_the_signal_and_paid_out():
    e = engine()
    offer(e, "r", 0, .30, 50), offer(e, "a", 1, .28, 50), offer(e, "b", 0, .40, 50)
    cheap_trades(e, T)
    assert not e.log                                         # signal only
    run(e, T + 2, T + 3)
    a = e.acc["A"]
    cost = 20 * sum(p + R.fee(p) for p in (.30, .28, .40))
    assert [x["shares"] for x in e.log] == [20, 20, 20] and a["cash"] == pytest.approx(500 - cost) and a["sets"][0]["state"] == "hold"
    for i, v in (("r", 0.), ("a", 1.), ("b", 1.)):
        e.settle(END + 600, i, v)
    assert a["cash"] == pytest.approx(520 - cost) and a["done"] == pytest.approx(20 - cost) and not a["sets"]


def test_no_start_when_the_gap_is_too_small_or_prices_are_old():
    e = engine()
    cheap_trades(e, T, (.30, .29, .41))                      # 1.00 with fees above 0.99
    assert not e.acc["A"]["sets"]
    e = engine()
    e.trade(T, "r", 0, .30), e.trade(T + 61, "a", 1, .28), e.trade(T + 61, "b", 0, .40), e.step(T + 63)
    assert not e.acc["A"]["sets"]
    e = engine()
    e.trade(T, "r", 0, .30), e.trade(T + 60, "a", 1, .28), e.trade(T + 60, "b", 0, .40), e.step(T + 62)
    assert len(e.acc["A"]["sets"]) == 1


@pytest.mark.parametrize("before,n", [(86401, 0), (86300, 1), (1801, 1), (1700, 0)])
def test_start_only_in_the_last_day_and_not_in_the_last_half_hour(before, n):
    e = engine(t0=END - 90000)
    cheap_trades(e, END - before)
    assert len(e.acc["A"]["sets"]) == n


def test_ten_minutes_between_starts():
    e = engine()
    cheap_trades(e, T), cheap_trades(e, T + 599)
    assert e.acc["A"]["n"]["starts"] == 1
    cheap_trades(e, T + 600)
    assert e.acc["A"]["n"]["starts"] == 2


def test_waits_for_the_missing_side_and_may_pay_up_to_break_even():
    e = engine(rate=0)
    offer(e, "r", 0, .30, 50), offer(e, "a", 1, .28, 50), offer(e, "b", 0, .45, 50)
    cheap_trades(e, T), run(e, T + 2, T + 10800)
    x = e.acc["A"]["sets"][0]
    assert x["sh"] == [20, 20, 0] and x["state"] == "wait"
    offer(e, "b", 0, .419, 50), run(e, T + 10801, T + 10805)      # 0.999: one tenth of a cent too dear
    assert x["sh"][2] == 0
    offer(e, "b", 0, .418, 50), run(e, T + 10806, T + 10809)
    assert x["state"] == "hold" and sum(x["cost"]) == pytest.approx(20 * .998)


def test_missing_side_never_comes_then_the_single_sides_are_sold():
    e = engine(rate=0)
    offer(e, "r", 0, .30, 50, bid=.25), offer(e, "a", 1, .28, 50, bid=.27), offer(e, "b", 0, .60, 50)
    cheap_trades(e, T), run(e, T + 2, T + A.WAIT - 1)
    assert e.acc["A"]["sets"][0]["state"] == "wait"
    run(e, T + A.WAIT, T + A.WAIT + 3)
    a = e.acc["A"]
    assert not a["sets"] and a["done"] == pytest.approx(20 * (.25 - .30 + .27 - .28)) and a["cash"] == pytest.approx(500 + a["done"]) and a["n"]["single"] == 1


def test_wait_ends_five_minutes_before_noon():
    e = engine(rate=0)
    offer(e, "r", 0, .30, 50, bid=.25), offer(e, "a", 1, .60, 50), offer(e, "b", 0, .60, 50)
    cheap_trades(e, END - 3000), run(e, END - 2998, END - 301)
    assert e.acc["A"]["sets"]
    run(e, END - 300, END - 297)
    assert not e.acc["A"]["sets"]


def test_nothing_is_sold_after_the_end():
    e = engine(rate=0)
    offer(e, "r", 0, .30, 50), offer(e, "a", 1, .60, 50), offer(e, "b", 0, .60, 50)            # nobody buys our single side
    cheap_trades(e, END - 3000), run(e, END - 2998, END - 1)
    assert e.acc["A"]["sets"][0]["state"] == "sell"
    offer(e, "r", 0, None, 0, bid=.9), run(e, END, END + 5)
    x = e.acc["A"]["sets"][0]
    assert x["state"] == "hold" and x["sh"] == [20, 0, 0] and e.acc["A"]["cash"] == pytest.approx(494)
    e.settle(END + 600, "r", 1.)
    assert e.acc["A"]["cash"] == pytest.approx(514) and not e.acc["A"]["sets"]


def test_only_a_part_is_offered():
    e = engine(rate=0)
    offer(e, "r", 0, .30, 12, bid=.2), offer(e, "a", 1, .28, 50, bid=.2), offer(e, "b", 0, .40, 6, bid=.3)
    cheap_trades(e, T), run(e, T + 2, T + 5)
    x = e.acc["A"]["sets"][0]
    assert x["size"] == 12 and x["sh"] == [12, 12, 6]
    run(e, T + 6, T + A.WAIT + 3)                            # 6 full sets stay, 6 + 6 single shares are sold
    assert e.worth(e.acc["A"]) == pytest.approx(500 + 6 * (.2 - .3 + .2 - .28))         # the loss of the sale counts at once
    assert x["sh"] == [6, 6, 6] and x["state"] == "hold"
    assert balance(e) == pytest.approx(500)
    for i, v in (("r", 1.), ("a", 1.), ("b", 0.)):
        e.settle(END + 60, i, v)
    assert e.acc["A"]["cash"] == pytest.approx(500 + 6 * .02 + 6 * (.2 - .3 + .2 - .28))


def test_a_rest_of_one_to_four_shares_is_never_left():
    e = engine(rate=0)
    offer(e, "r", 0, .30, 20), offer(e, "a", 1, .28, 20), offer(e, "b", 0, .40, 18)
    cheap_trades(e, T), run(e, T + 2, T + 5)
    assert e.acc["A"]["sets"][0]["sh"] == [20, 20, 15]


def test_same_offer_is_used_once_and_new_shares_count():
    b = A.Book()
    b.full([(.6, 10)], [(.7, 30)])
    b.use("A", ("a", .7), 20)
    assert b.offers("A", 0)[0][:2] == (.7, 10) and b.offers("B", 0)[0][:2] == (.7, 30)
    b.change("a", .7, 45)                                    # 15 new shares
    assert b.offers("A", 0)[0][1] == 25
    b.change("a", .7, 12)                                    # others bought: what is left counts as used
    assert not b.offers("A", 0)
    b.change("a", .7, 0), b.change("a", .7, 9)
    assert b.offers("A", 0)[0][1] == 9
    b.use("A", ("b", .6), 4)                                 # buying No uses the same buyers as selling Yes
    assert b.offers("A", 1)[0][:2] == (pytest.approx(.4), 6) and b.bids("A", 0)[0][:2] == (.6, 6)
    b.full([(.6, 3)], [])
    assert not b.bids("A", 0)


def test_second_set_does_not_buy_the_same_offer_again():
    e = engine(rate=0)
    offer(e, "r", 0, .30, 22), offer(e, "a", 1, .28, 100), offer(e, "b", 0, .40, 100)
    cheap_trades(e, T), run(e, T + 2, T + 599), cheap_trades(e, T + 600), run(e, T + 602, T + 700)
    first, second = e.acc["A"]["sets"]
    assert first["state"] == "hold" and second["sh"] == [0, 20, 20]


def test_lost_connection_stops_buying():
    e = engine()
    offer(e, "r", 0, .30, 50), offer(e, "a", 1, .28, 50), offer(e, "b", 0, .40, 50)
    [b.lost() for b in e.books.values()]
    cheap_trades(e, T), run(e, T + 2, T + 100)
    assert e.acc["A"]["sets"][0]["size"] == 0
    offer(e, "r", 0, .30, 50), run(e, T + 101, T + 104)
    assert e.acc["A"]["sets"][0]["sh"] == [20, 0, 0]


def test_offer_gone_after_the_signal_is_a_miss():
    e = engine()
    offer(e, "r", 0, .30, 50)
    cheap_trades(e, T)
    offer(e, "r", 0, .35, 50), run(e, T + 2, T + 10)
    assert e.acc["A"]["sets"][0]["size"] == 0 and e.acc["A"]["n"]["missed"] == 1


def test_no_cash_and_stop_level():
    e = engine(rate=0)
    e.acc["A"]["cash"] = 260.
    e.acc["A"]["sets"] = [dict(n=9, key="r:0", t=T, until=END, lim=[.3, .28, .4], size=255, sh=[0, 0, 0], cost=[0., 0., 0.], back=0., sig=0, state="wait", first=0, paid=[None] * 3)]
    offer(e, "r", 0, .30, 4), offer(e, "a", 1, .28, 4), offer(e, "b", 0, .40, 4)
    cheap_trades(e, T)
    [offer(e, i, y, p, 50) for i, y, p in (("r", 0, .30), ("a", 1, .28), ("b", 0, .40))]
    e.acc["A"]["sets"][0]["sh"] = [255, 255, 0]              # only side b is missing; it needs the cash
    e.acc["A"]["sets"][0]["cost"] = [0., 0., 0.]
    run(e, T + 2, T + 3)
    assert e.acc["A"]["sets"][1]["size"] == 5                 # $5 free: 5 shares
    e = engine()
    e.acc["A"]["cash"] = 249.
    cheap_trades(e, T)
    assert not e.acc["A"]["sets"]


def ready(only, S=40500., v=.008):
    e = engine(rate=0, only=only)
    e.vol[("bitcoin", END)] = R.Vol([(T - 60, v)] * 12)
    e.spots["bitcoin"] = (T, S)
    return e


def test_filter_buys_the_first_side_only_when_it_is_cheap_against_binance():
    e = ready("AB")
    f = R.fair(e.S["r:0"], 40500., .008, T)
    assert sum(f) == pytest.approx(1) and min(f) > .05
    p = [round(f[0] + .02, 3), round(f[1] - .02, 3), round(f[2] - .02, 3)]        # range too dear, the others 2c cheap
    [offer(e, i, y, q, 50) for (i, y), q in zip([("r", 0), ("a", 1), ("b", 0)], p)]
    cheap_trades(e, T, p)
    for t in range(int(T) + 2, int(T) + 4):
        e.spots["bitcoin"] = (t, 40500.)
        e.step(t)
    assert [x["bet"] for x in e.log if x["account"] == "B"] == ["No a", "Yes b"] and [x["bet"] for x in e.log if x["account"] == "A"] == ["Yes r", "No a", "Yes b"]
    assert all(x["fair"] == pytest.approx(f[1 if x["bet"] == "No a" else 2], abs=1e-3) for x in e.log if x["account"] == "B")


def test_filter_needs_a_fresh_binance_price():
    e = ready("B")
    [offer(e, i, y, q, 50) for i, y, q in (("r", 0, .01), ("a", 1, .01), ("b", 0, .01))]
    cheap_trades(e, T, (.01, .01, .01)), run(e, T + 16, T + 30)
    assert e.acc["B"]["sets"][0]["size"] == 0


def test_random_account_starts_without_a_gap_and_lowers_its_limits():
    e = ready("ABC")
    for n in range(60):
        cheap_trades(e, T + 700 * n / 10, (.30, .30, .41))   # 1.01: no gap
    a = e.acc["C"]
    assert not e.acc["A"]["sets"] and not e.acc["B"]["sets"] and 1 <= a["n"]["starts"] <= 7
    assert sum(a["sets"][0]["lim"]) == pytest.approx(.99) and a["sets"][0]["lim"][0] == pytest.approx(.30 - .02 / 3)


def test_starts_equal_the_replay_on_a_real_day():
    e = A.Engine(seed=1)
    t0 = DAY["end"] - 86400 - 1800
    e.now, e.sec = t0, t0
    e.watch(day_markets(), R.build(day_markets()))
    e.acc = {"A": e.acc["A"]}
    got, old = [], e.start

    def start(t, s):
        n = len(e.acc["A"]["sets"])
        old(t, s)
        got.extend([t, s["lo"], s["hi"], s["y"], x["lim"]] for x in e.acc["A"]["sets"][n:])
    e.start = start
    for t, y, p, n, i in sorted((t, y, p, n, m["id"]) for m in DAY["markets"] for t, y, p, n in m["trades"]):
        e.trade(t, i, y, p)
    e.step(DAY["end"])
    got.sort(key=lambda z: (z[0], str(z[1]), z[3]))
    assert len(DAY["starts"]) > 20
    assert [g[:4] for g in got] == [w[:4] for w in DAY["starts"]]
    assert all(g[4] == pytest.approx(w[4], abs=1e-5) for g, w in zip(got, DAY["starts"]))


def both(only="AD", sizes=(50, 50)):
    """A set and its opposite are bought in full: together they hold Yes and No of all three markets."""
    e = engine(rate=0, only=only)
    e.watch(markets(0), R.build(markets(0)))
    offer(e, "r", 0, .30, sizes[0]), offer(e, "a", 1, .28, 50), offer(e, "b", 0, .40, 50)
    cheap_trades(e, T), run(e, T + 2, T + 3)
    offer(e, "r", 1, .68, sizes[1]), offer(e, "a", 0, .70, 50), offer(e, "b", 1, .59, 50)       # 1.97 for a payout of 2
    for i, y, p in (("r", 1, .68), ("a", 0, .70), ("b", 1, .59)):
        e.trade(T + 10, i, y, p)
    run(e, T + 11, T + 13)
    return e


def test_opposite_bets_are_merged_after_a_minute_and_only_in_d():
    e = both()
    a, d = e.acc["A"], e.acc["D"]
    assert [x["state"] for x in d["sets"]] == ["hold", "hold"] and a["cash"] == d["cash"] == pytest.approx(500 - 20 * 2.95)
    run(e, T + 14, T + 71)
    assert len(d["sets"]) == 2                               # the second set was complete at T + 12
    run(e, T + 72, T + 73)
    assert not d["sets"] and d["cash"] == pytest.approx(501) and d["done"] == pytest.approx(1) and (d["n"]["merges"], d["n"]["merged"]) == (3, 60)
    assert len(a["sets"]) == 2 and a["cash"] == pytest.approx(441)
    for i, v in (("r", 0.), ("a", 1.), ("b", 1.)):
        e.settle(END + 60, i, v)
    assert a["done"] == pytest.approx(1) and a["cash"] == pytest.approx(501) and d["cash"] == pytest.approx(501)


@pytest.mark.parametrize("result", [(1., 1., 0.), (0., 1., 1.), (0., 0., 0.), (.5, .5, .5)])
def test_a_merge_of_a_part_never_changes_the_final_result(result):
    e = both(sizes=(12, 50))
    run(e, T + 14, T + 200)
    a, d = e.acc["A"], e.acc["D"]
    assert sorted(x["sh"] for x in d["sets"]) == [[8, 8, 8]] and d["n"]["merged"] == 36 and d["cash"] == pytest.approx(a["cash"] + 36)
    for i, v in zip("rab", result):
        e.settle(END + 60, i, v)
    assert not a["sets"] and not d["sets"] and d["done"] == pytest.approx(a["done"]) and d["cash"] == pytest.approx(a["cash"])


def test_waiting_sets_and_ended_markets_are_not_merged():
    e = both()
    e.acc["D"]["sets"][1]["state"], e.acc["D"]["sets"][1]["until"] = "wait", END - 300
    e.acc["D"]["sets"][1]["sh"][2] = 0
    offer(e, "b", 1, .90, 50)                                # the missing side stays too dear
    run(e, T + 14, T + 200)
    assert len(e.acc["D"]["sets"]) == 2 and "merged" not in e.acc["D"]["n"]
    e = both()
    run(e, END, END + 100)
    assert len(e.acc["D"]["sets"]) == 2 and "merged" not in e.acc["D"]["n"]


def test_an_account_added_later_starts_fresh_and_leaves_the_others_alone():
    e = both(only="ABC")
    old = json.loads(json.dumps(e.dump()))
    assert "D" not in old["acc"]
    n = A.Engine(json.loads(json.dumps(old)), seed=1)
    assert {k: n.acc[k] for k in "ABC"} == old["acc"] and n.acc["D"]["cash"] == 500 and n.acc["D"]["began"] == old["now"] and not n.acc["D"]["sets"]
    assert A.Engine(json.loads(json.dumps(n.dump())), seed=1).acc == n.acc


def wild(only, monkeypatch, check=lambda e: None):
    import random
    monkeypatch.setattr(A, "WAIT", 900)
    r, e = random.Random(4), engine(only=only)
    e.watch(markets(), R.build(markets()))
    e.vol[("bitcoin", END)] = R.Vol([(T - 60, .004)] * 12)
    for k in range(12000):
        t = T + k
        i, y = r.choice([(i, y) for i in "rab" for y in (0, 1)])
        p = round(abs(y - {"r": .30, "a": .71, "b": .40}[i]) + r.uniform(-.05, .05), 3)
        if k % 7 == 0:
            offer(e, i, y, p, r.randint(1, 60), bid=round(p - .01, 3))
        if k % 5 == 0:
            e.trade(t, i, y, p)
        e.spots["bitcoin"] = (t, 41000 + r.uniform(-300, 300))
        e.step(t)
        check(e)
    return e


def test_money_adds_up_with_merges_and_other_accounts_do_not_change(monkeypatch):
    def check(e):
        assert balance(e, "D") == pytest.approx(500, abs=1e-6) and e.acc["D"]["cash"] >= -1e-6 and e.free(e.acc["D"], e.S) >= -1e-6
    e, old = wild("ABCD", monkeypatch, check), wild("ABC", monkeypatch)
    assert {n: e.acc[n] for n in "ABC"} == old.acc and e.acc["D"]["n"]["merged"] > 500 and e.acc["D"]["n"]["full"] >= e.acc["A"]["n"]["full"]
    run(e, T + 12000, END)
    for i, v in (("r", 1.), ("a", 1.), ("b", 0.)):
        e.settle(END + 60, i, v)
    d = e.acc["D"]
    assert not d["sets"] and d["cash"] == pytest.approx(500 + d["done"]) and d["done"] == pytest.approx(sum(x["profit"] for x in e.log if x["what"] == "done" and x["account"] == "D"))


def test_restart_in_the_middle_changes_nothing():
    def play(cut):
        e = engine(rate=0)
        offer(e, "r", 0, .30, 50), offer(e, "a", 1, .28, 50), offer(e, "b", 0, .45, 50)
        cheap_trades(e, T), run(e, T + 2, T + 50)
        if cut:
            e = A.Engine(json.loads(json.dumps(e.dump())), seed=1)
            [offer(e, i, y, p, 50) for i, y, p in (("r", 0, .30), ("a", 1, .28), ("b", 0, .45))]
        run(e, T + 51, T + 700), cheap_trades(e, T + 701), offer(e, "b", 0, .40, 60), run(e, T + 703, T + 720)
        return e
    a, b = play(False), play(True)
    assert a.acc["A"] == b.acc["A"] and len(a.acc["A"]["sets"]) == 2


def test_money_adds_up_on_a_wild_book(monkeypatch):
    import random
    monkeypatch.setattr(A, "WAIT", 900)
    r, e = random.Random(4), engine()
    e.vol[("bitcoin", END)] = R.Vol([(T - 60, .004)] * 12)
    e.acc = {n: dict(cash=500., sets=[], starts={}, n={}, done=0., next=1) for n in "ABC"}
    for k in range(20000):
        t = T + k
        i, y = r.choice([("r", 0), ("a", 1), ("b", 0)])
        p = round({"r": .30, "a": .29, "b": .40}[i] + r.uniform(-.05, .05), 3)
        if k % 7 == 0:
            up = .2 if i == "b" and 8000 < k < 12000 else 0      # real trades look cheap, but nobody sells there
            offer(e, i, y, round(p + up, 3), r.randint(1, 60), bid=round(p - .01, 3))
        if k % 5 == 0:
            e.trade(t, i, y, p)
        e.spots["bitcoin"] = (t, 41000 + r.uniform(-300, 300))
        e.step(t)
        for n in "ABC":
            assert balance(e, n) == pytest.approx(500, abs=1e-6) and e.acc[n]["cash"] >= -1e-6 and e.free(e.acc[n], e.S) >= -1e-6
    assert all(e.acc[n]["n"].get("full", 0) > 3 for n in "ABC") and any(e.acc[n]["n"].get("single", 0) for n in "ABC")
    run(e, T + 20000, END)
    for i, v in (("r", 1.), ("a", 1.), ("b", 0.)):
        e.settle(END + 60, i, v)
    for n in "ABC":
        a = e.acc[n]
        assert not a["sets"] and a["cash"] == pytest.approx(500 + a["done"]) and a["done"] == pytest.approx(sum(x["profit"] for x in e.log if x["what"] == "done" and x["account"] == n))


def test_a_stopped_account_starts_nothing_but_finishes_what_it_holds(monkeypatch):
    monkeypatch.setattr(A, "STOPPED", {"D"})
    e = engine(only="AD")
    offer(e, "r", 0, .30, 50), offer(e, "a", 1, .28, 50), offer(e, "b", 0, .40, 50)
    cheap_trades(e, T)
    run(e, T + 2, T + 3)
    assert len(e.acc["A"]["sets"]) == 1 and not e.acc["D"]["sets"] and e.acc["D"]["cash"] == 500
    monkeypatch.setattr(A, "STOPPED", set())                 # D buys two of three sides, then it is stopped
    e = engine(only="D")
    offer(e, "r", 0, .30, 50), offer(e, "a", 1, .28, 50)
    cheap_trades(e, T)
    run(e, T + 2, T + 3)
    monkeypatch.setattr(A, "STOPPED", {"D"})
    offer(e, "b", 0, .40, 50)
    run(e, T + 4, T + 6)
    assert e.acc["D"]["n"]["full"] == 1
    monkeypatch.setattr(A, "STOPPED", set())                 # a start without any purchase is dropped
    e = engine(only="D")
    cheap_trades(e, T)
    assert e.acc["D"]["sets"]
    monkeypatch.setattr(A, "STOPPED", {"D"})
    run(e, T + 2, T + 3)
    assert not e.acc["D"]["sets"]


def test_c_and_d_are_stopped(): assert LIVE_STOPPED == {"C", "D"}
