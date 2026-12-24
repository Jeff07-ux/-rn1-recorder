import csv, json, sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]
import paper_sets as P
import sets_report as Q
from sets_account import Engine
from test_paper_sets import LIST, bot, begin, book, T, END
from test_sets_rule import DAY, day_markets

RES = {m["id"]: m["yes"] for m in DAY["markets"]}
TR = {m["id"]: m["trades"] for m in DAY["markets"]}


@pytest.mark.parametrize("name", "ABC")
def test_replay_equals_the_backtest_of_a_real_day(name):
    assert Q.replay(day_markets(), TR, {"ethereum": DAY["spot"]}, RES, name) == pytest.approx(DAY["profit"][name], abs=2e-3)


def test_replay_with_merging_frees_cash_for_more_sets():
    a, d, rich = (Q.replay(day_markets(), TR, {"ethereum": DAY["spot"]}, RES, n, bank=b) for n, b in (("A", 60), ("D", 60), ("A", 1e6)))
    assert a != d and Q.replay(day_markets(), TR, {"ethereum": DAY["spot"]}, RES, "D", bank=1e6) == pytest.approx(rich)      # with enough cash merging changes nothing


def test_replay_skips_a_set_without_result():
    r = dict(RES)
    gone = [m["id"] for m in day_markets() if m["kind"] == "range"]
    assert Q.replay(day_markets(), TR, {"ethereum": DAY["spot"]}, {k: v for k, v in r.items() if k not in gone}, "A") == 0


def test_noons_follow_new_york_summer_time():
    a = P.R.when("2027-03-12T18:00:00Z")
    n = Q.noons_between(a, a + 4 * 86400)
    assert [P.utc(x) for x in n] == ["2027-03-13T17:00:00Z", "2027-03-14T16:00:00Z", "2027-03-15T16:00:00Z", "2027-03-16T16:00:00Z"]


def row(end, n, p):
    return dict(what="done", end=str(int(end)), account=n, profit=str(p))


def state(began, **acc):
    e = Engine()
    for n, v in acc.items():
        e.acc[n].update(v)
    return dict(engine=e.dump(), meta=dict(began=began, good=36000, bad=1800, last=0, lines=0, bal=0))


def test_only_full_days_count_and_empty_days_are_zero():
    s = state(END - 90000, A=dict(done=3.5, n=dict(starts=9, full=4, single=2, single_cost=-1.25)))
    log = [row(END, "A", 2.), row(END, "A", 1.5), row(END - 86400, "A", 50)]
    text = Q.scorecard(s, log, {str(int(END)): dict(A=5., B=6., C=7.)}, END + 2 * 86400 + 7200)
    assert "3 full days finished" in text and "Hours with all prices: 10.0, without: 0.5" in text
    assert "| 2026-12-24 | +3.50 | +5.00 | +0.00 | +6.00 | +0.00 | +7.00 | +0.00 | - |" in text and "| 2026-12-26 | +0.00 | - |" in text
    line = next(x for x in text.splitlines() if x.startswith("| A |"))
    assert "**+3.50**" in line and "+1.17" in line and "| 9 | 6 | 4 | 2 (-1.25) |" in line and "+50" not in text


def test_a_day_with_unpaid_sets_waits(tmp_path):
    b = bot(tmp_path, END - 86400)
    b.meta["began"] = END - 86400
    begin(b), b.message(book("bY", asks=[(.40, 50)]), T), b.second(T + 1), b.second(T + 2), b.second(T + 3), b.save()
    s = json.loads((tmp_path / "state.json").read_text())
    assert "0 full days finished" in Q.scorecard(s, [], {}, END + 7200)
    b.pay(END + 600, {"r": 0., "a": 1., "b": 1.}), b.save()
    s, log = json.loads((tmp_path / "state.json").read_text()), list(csv.DictReader((tmp_path / "log.csv").open(encoding="utf-8")))
    text = Q.scorecard(s, log, {}, END + 7200)
    assert "1 full days finished" in text and "| 2026-12-24 | +0.40 | - |" in text


def test_an_account_added_later_counts_only_its_own_full_days():
    ends = [END + 86400 * k for k in range(8)]
    s = state(END - 86400, D=dict(began=END + 3600, n=dict(merges=4, merged=80)))      # one hour into the second day: its first full day is the third
    log = [row(e, "A", 1) for e in ends] + [row(e, "D", 3) for e in ends[1:]]
    text = Q.scorecard(s, log, {}, ends[-1] + 7200)
    assert "D minus A: +2.00 a day (+2.00 to +2.00), 6 days" in text and "four paper accounts" in text and "$80 in 4 merges" in text
    assert "| 2026-12-25 | +1.00 | - | +0.00 | - | +0.00 | - | - | - |" in text and "| 2026-12-26 | +1.00 | - | +0.00 | - | +0.00 | - | +3.00 | - |" in text


def test_a_state_from_before_account_d_still_gives_a_scorecard():
    s = state(END - 86400)
    del s["engine"]["acc"]["D"]                              # a run with the old code saves its state, the report is already the new one
    text = Q.scorecard(s, [row(END, "A", 2.)], {}, END + 7200)
    assert "| 2026-12-24 | +2.00 | - | +0.00 | - | +0.00 | - | - | - |" in text and "| D |" not in text


def test_ranges_after_five_days():
    ends = [END + 86400 * k for k in range(6)]
    log = [row(e, n, v) for k, e in enumerate(ends) for n, v in (("A", 1 + k % 2), ("B", 4 + k % 2), ("C", 2))]
    text = Q.scorecard(state(END - 86400), log, {}, ends[-1] + 7200)
    assert "+1.50 (+1.17 to +1.83)" in text and "B minus A: +3.00 a day (+3.00 to +3.00)" in text


def test_main_keeps_replays_and_tries_again_after_an_error(tmp_path):
    (tmp_path / "state.json").write_text(json.dumps(state(END - 86400)))

    class Web:
        n = 0

        def day(self, d):
            self.n += 1
            if self.n == 1:
                raise OSError("down")
            return dict(A=1., B=2., C=3.) if self.n == 2 else None
    w = Web()
    for _ in range(3):
        Q.main(tmp_path, w, END + 7200)
    assert w.n == 2 and "| 2026-12-24 | +0.00 | +1.00 |" in (tmp_path / "SCORECARD.md").read_text(encoding="utf-8")


def test_trades_are_read_page_by_page():
    w, pages = Q.Past(), [dict(data=[dict(timestamp=90, outcome_index=0, side="SELL", price=.3, size=5)], pagination=dict(next_cursor="x")), dict(data=[dict(timestamp=40, outcome_index=1, side="BUY", price=.2, size=7)], pagination=dict(next_cursor="y"))]
    w.get = lambda url, **k: pages.pop(0)
    assert w.trades("m", 50) == [(90, 1, .7, 5.)] and not pages
