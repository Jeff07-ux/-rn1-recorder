import json

import low_report as P
import low_rule as R
import paper_low as B


def test_volumes_maps_taker_trades_to_the_bids_they_hit():
    v = R.volumes([(0, False, 0.01, 10), (1, True, 0.99, 20), (1, False, 0.01, 5), (0, True, 0.999, 7), (0, True, 0.98, 99), (1, False, 0.5, 99)])
    assert v == [[30, 0.0], [5, 7]]


def test_fill_waits_for_the_queue_but_a_lower_trade_fills():
    assert R.fill([80, 0], 100) == 0
    assert R.fill([130, 0], 100) == 30
    assert R.fill([0, 20], 97000) == 20
    assert R.fill([900, 5], 0) == 50
    assert R.fill([900, 5], 0, 5) == 5


def test_result_pair_and_single():
    pair = R.result([[50, 0], [50, 0]], (0, 0), True)
    assert (pair["cost"], pair["pnl"]) == (1.0, 49.0)
    one = R.result([[0, 0], [50, 0]], (0, 0), True)
    assert (one["cost"], one["pnl"]) == (0.5, -0.5)


def test_keep_needs_both_sides():
    assert R.keep(0, 100) and not R.keep(0, 101) and not R.keep(14000, 0) and not R.keep(None, 0)


def test_queue_by_server_time_with_late_message():
    q = R.Queue()
    q.add(10.0, 0)
    q.add(12.0, 14000)
    q.add(11.0, 500)
    assert [q.at(9.9), q.at(10.5), q.at(11.5), q.at(20)] == [None, 0, 500, 14000]


def test_note_reads_snapshot_and_changes():
    q = [R.Queue(), R.Queue()]
    B.note(dict(event_type="book", asset_id="a", timestamp="10000", bids=[dict(price="0.01", size="7"), dict(price="0.02", size="9")]), ["a", "b"], q)
    B.note(dict(event_type="book", asset_id="b", timestamp="10000", bids=[]), ["a", "b"], q)
    B.note(dict(event_type="price_change", timestamp="11000", price_changes=[dict(asset_id="b", side="BUY", price="0.01", size="300"), dict(asset_id="a", side="SELL", price="0.01", size="1"), dict(asset_id="a", side="BUY", price="0.02", size="1")]), ["a", "b"], q)
    assert [x.at(10.5) for x in q] == [7, 0] and [x.at(11) for x in q] == [7, 300]


def test_arrival_uses_delay_and_falls_back_to_a_later_look():
    q = [R.Queue(), R.Queue()]
    for x in q:
        x.add(100.0, 0)
        x.add(100.3, 5000)
    assert B.arrival(q, [], 100.0, 0.1)["ahead"] == [0, 0]
    assert B.arrival(q, [], 100.0, 0.3)["ahead"] == [5000, 5000]
    e = [R.Queue(), R.Queue()]
    a = B.arrival(e, [[0.1, 1, 2], [0.18, 9, 9], [0.4, 3, 4]], 100.0, 0.1)        # 0.18 shows the book of 0.13, before our order lands at 0.15
    assert a["ahead"] == [3, 4] and a["src"] == "http"
    assert B.arrival(e, [], 100.0, 0.1)["ahead"] is None


def test_skew_corrects_a_slow_clock():
    assert abs(B.skew([-0.4, -0.41, -0.39], 0.07) - 0.435) < 1e-9 and B.skew([], 0.07) == 0


def test_store_survives_a_restart(tmp_path):
    a = B.Store(tmp_path)
    a.put(dict(s=2, state="kept"))
    a.put(dict(s=1, state="kept"))
    a.put(dict(s=2, state="kept", vol=1))
    b = B.Store(tmp_path)
    assert list(b.w) == [1, 2] and b.w[2]["vol"] == 1


def row(i, state="kept", ahead=(0, 0), vol=((0, 0), (50, 0)), up=True):
    return dict(s=i * 300, state=state, ahead=list(ahead), delays={"0.0": list(ahead)}, trip=0.1, send=18.0, lag=0.05, src="ws", vol=[list(v) for v in vol], up_won=up)


def test_report_money_and_verdict():
    rows = [row(i) for i in range(288 * 15)]
    for i in range(0, len(rows), 60):
        rows[i]["vol"] = [[50, 0], [50, 0]]
    t = P.table(rows, lambda r: r["ahead"], 50)
    assert t["pairs"] == 72 and t["singles"] == 4320 - 72 and abs(t["pnl"] - (72 * 49 - 4248 * 0.5)) < 1e-6
    assert t["lo"] > 0 and "above zero" in P.build(rows)
    bad = [row(i, "cancelled", (0, 14000)) for i in range(200)]
    assert "FAILS" in P.build(bad)
    assert "Too early" in P.build([]) and "Too early" in P.build([dict(s=300, state="missed")])


def test_report_reads_file(tmp_path):
    (tmp_path / "windows.jsonl").write_text(json.dumps(row(1)) + "\n")
    assert "| **Main: kept windows, 50 shares** | 1 | 0 | 1 (0) | $0.50 | $-0.50 |" in P.build([json.loads((tmp_path / "windows.jsonl").read_text())])
