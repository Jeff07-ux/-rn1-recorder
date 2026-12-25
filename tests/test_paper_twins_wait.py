"""Rules of the three accounts of paper_twins_wait.py on hand-made books."""
import json

import paper_twins as W
import paper_twins_wait as T
from test_paper_twins import FLAT, T0, book, mk


def part(a, b, size=100.0):
    return dict(key="2026122512", ms=[mk("a"), mk("b", "year")], books={"a": book(a, size), "b": book(b, size)}, spot={}, span=(T0, T0 + 200))


def play(a, b, tmp_path, size=100.0):
    S = T.load(tmp_path)
    return *T.play(part(a, b, size), S, {}), S


def row(led, name):
    return dict(zip(T.LEDGER, next(x for x in led if x[0] == name)))


def test_L_does_exactly_what_paper_twins_does(tmp_path):
    cases = [([(T0 - 10, .22, .23)], FLAT), ([(T0 - 10, .20, .23), (T0 + 50, .22, .23)], [(T0 - 10, .20, .21), (T0 + 50.3, .20, .212)]),
             ([(T0 - 10, .20, .23), (T0 + 50, .22, .23)], [(T0 - 10, .20, .21), (T0 + 50.3, .20, .26)]), ([(T0 - 10, .22, .23), (T0 + 90, .20, .205)], [(T0 - 10, .20, .21), (T0 + 90, .206, .21)])]
    for a, b in cases:
        led, tr, S = play(a, b, tmp_path)
        st = {"cash": 500.0, "pos": {}}
        r = W.play(part(a, b), st, {}, {}, 0.0)
        x = row(led, "L")
        assert [x[k] for k in ("buys", "sells", "missed", "one_sided", "one_sided_cost", "bought", "closed_profit", "cash")] == [*r[0][2:9], st["cash"]]
        assert S["acc"]["L"]["pos"] == st["pos"]


def test_short_gap_is_left_alone_and_an_old_one_is_taken(tmp_path):
    short = [(T0 - 10, .20, .23), (T0 + 50, .22, .23), (T0 + 50.7, .20, .23)]
    led, _, _ = play(short, FLAT, tmp_path)
    assert row(led, "L")["attempts"] == 1 and row(led, "A")["attempts"] == row(led, "B")["attempts"] == 0
    led, _, S = play([(T0 - 10, .20, .23), (T0 + 50, .22, .23)], FLAT, tmp_path)
    assert row(led, "A")["buys"] >= 1 and row(led, "B")["buys"] >= 1 and S["acc"]["B"]["pos"]["b|a"][0] >= 100


def test_one_side_first_sends_nothing_more_when_the_old_side_is_gone(tmp_path):
    old_side_goes = [(T0 - 10, .20, .21), (T0 + 51.3, .20, .26)]                   # Yes b at .21 is there until 1.3 s after No a became cheap
    led, tr, S = play([(T0 - 10, .20, .23), (T0 + 50, .22, .23)], old_side_goes, tmp_path)
    a, b = row(led, "A"), row(led, "B")
    assert a["one_sided"] == 1 and a["one_sided_cost"] < 0
    assert b["missed"] == 1 and b["one_sided"] == 0 and S["acc"]["B"]["cash"] == 500 and not S["acc"]["B"]["pos"]


def test_one_side_first_is_undone_when_the_second_side_is_gone(tmp_path):
    led, tr, S = play([(T0 - 10, .20, .23), (T0 + 50, .22, .23), (T0 + 52, .19, .23)], FLAT, tmp_path)      # No a is gone 2 s later, after the first side has filled
    b = row(led, "B")
    assert b["one_sided"] == 1 and b["one_sided_cost"] < 0 and abs(S["acc"]["B"]["cash"] - 500 - b["closed_profit"]) < 1e-9


def test_state_files_and_scorecard(tmp_path, monkeypatch):
    monkeypatch.setattr(T.K, "results", lambda http, slugs: {})
    T.run_hour([part([(T0 - 10, .22, .23)], FLAT)], tmp_path, None)
    d = tmp_path / T.NAME
    assert json.loads((d / "state.json").read_text())["hour"] == "2026122512" and len((d / "ledger.csv").read_text().splitlines()) == 4
    assert "Ahead of L" in (d / "SCORECARD.md").read_text()
    monkeypatch.setattr(T.K, "results", lambda http, slugs: {"a": (0.0, T0 + 300), "b": (0.0, T0 + 300)})
    T.settle_only(tmp_path, None, T0 + 400)
    S = json.loads((d / "state.json").read_text())
    assert all(not x["pos"] and x["cash"] > 500 for x in S["acc"].values()) and "settled" in (d / "trades.csv").read_text()
