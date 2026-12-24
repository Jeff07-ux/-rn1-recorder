"""Gap measurement of B2 on small made-up books."""
import pytest

from gaps.b2_report import Pair, buy_both, replay


def test_both_books_are_walked_and_fees_paid():
    # YES B offered 0.40 x 10 then 0.45 x 100; NO A offered 0.55 x 20 (= YES A bid 0.45). No fee.
    n, cost = buy_both({.40: 10, .45: 100}, {.45: 20}, 0, 0)
    assert n == 10 and cost == pytest.approx(10 * .95)                 # the next 10 would cost exactly 1.00
    n, cost = buy_both({.40: 10}, {.45: 20}, .05, .05)
    assert n == 10 and cost == pytest.approx(10 * (.95 + .05 * .4 * .6 + .05 * .55 * .45))


def test_less_than_five_shares_or_no_gain_is_no_gap():
    assert buy_both({.40: 4}, {.45: 20}, 0, 0) == (0, 0)
    assert buy_both({.40: 10}, {.60: 4}, 0, 0) == (0, 0)
    assert buy_both({.50: 10}, {.50: 10}, 0, 0) == (0, 0)
    assert buy_both({}, {.50: 10}, 0, 0) == (0, 0)


def test_money_limit():
    n, cost = buy_both({.40: 1000}, {.50: 1000}, 0, 0, usd=90)
    assert n == pytest.approx(100) and cost == pytest.approx(90)


P = [Pair(0, "A", "B", 0, 0)]


def rows(*r):
    return [(ms, tok, kind, side, p, s) for ms, tok, kind, side, p, s in r]


def test_a_gap_has_a_length_and_what_is_left_later():
    r = rows((0, "A", "snapshot", "BUY", .45, 50), (0, "A", "snapshot", "SELL", .47, 50), (0, "B", "snapshot", "BUY", .40, 50), (0, "B", "snapshot", "SELL", .50, 50),
             (10_000, "B", "change", "SELL", .42, 10),                 # gap opens: .42 + .55 = .97
             (13_000, "B", "change", "SELL", .42, 6),                  # smaller, still open
             (16_000, "B", "change", "SELL", .42, 0))                  # gone
    g = replay(r, [], P, end_ms=60_000)
    assert len(g) == 1 and g[0]["seconds"] == 6 and not g[0]["cut"]
    assert g[0]["profit"] == pytest.approx(.30) and g[0]["left_1s"] == pytest.approx(.30) and g[0]["left_5s"] == pytest.approx(.18) and g[0]["left_30s"] == 0


def test_lost_connection_cuts_the_gap_and_a_new_snapshot_starts_again():
    r = rows((0, "A", "snapshot", "BUY", .45, 50), (0, "B", "snapshot", "SELL", .42, 10), (40_000, "B", "snapshot", "SELL", .42, 10))
    g = replay(r, [("B", 20_000, 40_000)], P, end_ms=50_000)
    assert [(x["start_ms"], x["seconds"], x["cut"]) for x in g] == [(0, 20, True), (40_000, 10, True)]
    assert g[0]["left_30s"] is None                                    # not known, so not counted as profit


def test_a_message_with_several_changes_is_one_moment():
    r = rows((0, "A", "snapshot", "BUY", .45, 50), (0, "B", "snapshot", "SELL", .50, 10), (5_000, "B", "change", "SELL", .42, 10), (5_000, "A", "change", "BUY", .45, 0), (5_000, "A", "change", "BUY", .41, 50))
    assert replay(r, [], P, end_ms=9_000) == []


def test_two_snapshots_with_different_levels_do_not_mix():
    r = rows((0, "A", "snapshot", "BUY", .45, 50), (0, "B", "snapshot", "SELL", .42, 10), (8_000, "B", "snapshot", "SELL", .60, 10))
    g = replay(r, [], P, end_ms=20_000)
    assert [x["seconds"] for x in g] == [8]


def test_slim_store_keeps_order_and_only_the_asked_books(tmp_path):
    import duckdb

    from gaps.record_pairs import SlimStore
    from pmr.recorder import Feed
    f = Feed()
    for i, (t, p) in enumerate([("Y", .5), ("N", .5), ("X", .1), ("Y", .6), ("Y", .7)]):
        f.books.append(Feed._row(1, 7, t, "change", "BUY", p, i, None, None, None, None))
    SlimStore(tmp_path, {"Y", "X"}).save(f)
    file = next(tmp_path.rglob("books_*.parquet")).as_posix()
    r = duckdb.sql(f"select token, price from read_parquet('{file}', file_row_number=true) order by recv_ms, file_row_number").fetchall()
    assert r == [("X", .1), ("Y", .5), ("Y", .6), ("Y", .7)] and f.books == []


def test_no_rows_about_books_that_were_never_asked_for(tmp_path):
    from gaps.record_pairs import SlimStore
    from pmr.recorder import Feed
    f = Feed()
    f._gap("N", 1, 1, "change_before_snapshot")
    f._gap("Y", 1, 5, "disconnected")
    SlimStore(tmp_path, {"Y"}).save(f)
    import pandas as pd
    assert pd.read_parquet(next(tmp_path.rglob("gaps_*.parquet"))).token.tolist() == ["Y"]


def test_a_gap_cut_by_a_restart_is_not_new_profit():
    from gaps.b2_report import join_cut
    g = lambda key, start, sec, cut, profit: dict(key=key, start_ms=start * 1000, seconds=sec, cut=cut, profit=profit)
    r = join_cut([g("a", 0, 100, True, 5.0), g("a", 160, 40, False, 6.0),       # goes on after the restart
                  g("a", 300, 10, False, 1.0),                                  # a new one: the last had really ended
                  g("b", 0, 100, True, 2.0), g("b", 5000, 10, False, 3.0)])     # too long without a view: new
    assert [(x["key"], x["seconds"], x["cut"], x["profit"]) for x in sorted(r, key=lambda x: (x["key"], x["start_ms"]))] == [
        ("a", 200, False, 5.0), ("a", 10, False, 1.0), ("b", 100, True, 2.0), ("b", 10, False, 3.0)]


def test_the_same_gap_seen_by_two_recorders_counts_once():
    from gaps.b2_report import join_cut
    g = lambda start, sec, cut, profit: dict(key="a", start_ms=start * 1000, seconds=sec, cut=cut, profit=profit)
    r = join_cut([g(0, 100, False, 5.0), g(60, 38, False, 4.0), g(200, 5, False, 1.0)])      # the second recorder saw the end of the first gap
    assert [(x["start_ms"], x["seconds"], x["profit"]) for x in r] == [(0, 100, 5.0), (200_000, 5, 1.0)]


def test_only_finished_cycles_are_uploaded_while_recording(tmp_path):
    from gaps.upload_cycles import ready
    for n in ("c_20261224_100000", "c_20261224_120000", "c_20261224_140000"):
        (tmp_path / n).mkdir()
    assert [x.name for x in ready(tmp_path, {"c_20261224_100000"}, everything=False)] == ["c_20261224_120000"]
    assert [x.name for x in ready(tmp_path, {"c_20261224_100000"}, everything=True)] == ["c_20261224_120000", "c_20261224_140000"]
