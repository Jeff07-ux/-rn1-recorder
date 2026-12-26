import pytest

import rec
from check import replay
from load import connect


def test_slugs_open_time_and_lead():
    t = 1_798_248_900                                              # a 5 and 15 minute border is 1798248600
    s = rec.slugs(t + 10, ["eth"])
    assert s["eth-updown-5m-1798248900"] == ("eth", "5m", t, t + 300)
    assert "eth-updown-5m-1798248600" in s                         # closed 10 s ago, still listening
    assert "eth-updown-5m-1798248600" not in rec.slugs(t + 91, ["eth"])
    assert "eth-updown-5m-1798249200" in rec.slugs(t + 121, ["eth"]) and "eth-updown-5m-1798249200" not in s
    assert all(int(k.rsplit("-", 1)[1]) % rec.LEN[v[1]] == 0 for k, v in s.items())


EV = {"eventMetadata": {"priceToBeat": 10.5}, "markets": [{"outcomes": '["Down", "Up"]', "clobTokenIds": '["1", "2"]', "outcomePrices": '["0", "1"]',
      "closed": True, "conditionId": "0xa", "feeSchedule": {"rate": 0.01, "takerOnly": True}, "orderPriceMinTickSize": 0.01, "orderMinSize": 5}]}


def test_market_row_reads_side_from_names():
    r = rec.market_row(EV, "x", ("eth", "5m", 1, 2))
    assert (r["up_token"], r["down_token"], r["outcome"], r["strike"], r["final"], r["fee_rate"]) == ("2", "1", "Up", 10.5, None, 0.01)


def test_unfinal_price_is_no_result():
    ev = {"markets": [{**EV["markets"][0], "outcomePrices": '["0.0005", "0.9995"]'}]}
    assert rec.market_row(ev, "x", ("eth", "5m", 1, 2))["outcome"] is None


def recorder(tmp_path, run="1"):
    r = rec.Books(tmp_path, run)
    r.tokens = {"U": ("eth-updown-5m-300", 1)}
    return r


def change(seq, price, size, bid, ask, side="BUY", ts=1):
    return {"event_type": "price_change", "timestamp": str(ts), "price_changes": [{"asset_id": "U", "price": price, "size": size, "side": side, "best_bid": bid, "best_ask": ask, "seq": seq}]}


SNAP = {"event_type": "book", "asset_id": "U", "timestamp": "1", "bids": [{"price": "0.4", "size": "5"}], "asks": [{"price": "0.6", "size": "5"}]}


def test_jump_is_found_once(tmp_path):
    r = recorder(tmp_path)
    assert r.message(change(5, "0.4", "1", "0.4", "0.6"), 1) == []
    assert r.message(change(6, "0.4", "2", "0.4", "0.6"), 1) == []
    assert r.message(change(9, "0.4", "3", "0.4", "0.6"), 1) == ["U"]
    assert r.message(change(8, "0.4", "3", "0.4", "0.6"), 1) == []     # a late one is no jump
    assert r.message(change(10, "0.4", "3", "0.4", "0.6"), 1) == []


def test_write_read_replay_and_overlap(tmp_path):
    for run, base in (("1", 1000), ("2", 1005)):                   # the second run overlaps the first
        r = recorder(tmp_path, run)
        r.message(SNAP, base)
        r.message(change(1, "0.45", "7", "0.45", "0.6", ts=2), base + 10)
        r.message(change(2, "0.45", "0", "0.4", "0.6", ts=3), base + 20)
        if run == "2":
            r.message(change(3, "0.5", "2", "0.5", "0.6", ts=4), base + 30)
        r.write()
    db = connect(str(tmp_path / "*" / "*"))
    assert db.execute("select seq from book where kind = 0 order by seq").fetchall() == [(1,), (2,), (3,)]
    rows = db.execute("select slug, up, kind, side, price, size, bid, ask, seq, snap, src, ts from book where kind < 2 and run = '1' order by rt, coalesce(seq, 0)").fetchall()
    x = replay(rows)
    assert x["checked"] == x["same_best"] == 2 and x["snapshots"] == 1 and not x["crossed"]


def test_replay_sees_a_wrong_book():
    rows = [("s", 1, 1, 0, .4, 5, None, None, None, 1, 0, 1), ("s", 1, 1, 1, .6, 5, None, None, None, 1, 0, 1), ("s", 1, 0, 0, .3, 5, .5, .6, 1, None, 0, 2)]
    x = replay(rows)
    assert x["checked"] == 1 and x["same_best"] == 0


def test_dead_job_stops_the_program(tmp_path, monkeypatch):
    import asyncio

    async def dead(self):
        raise ValueError("broken")

    async def idle(self, *a, **k):
        await asyncio.sleep(99)
    for n in ("handover", "clock", "verify", "minute", "feed"):
        monkeypatch.setattr(rec.Recorder, n, idle)
    monkeypatch.setattr(rec.Recorder, "plan", dead)
    with pytest.raises(ValueError):
        asyncio.run(rec.Recorder(["eth"], tmp_path, "1").run(1))


def test_book_process_keeps_order_and_reports(tmp_path):
    import json
    import queue
    i, o = queue.Queue(), queue.Queue()
    for x in (("token", "U", ("eth-updown-5m-300", 1)), ("raw", [(1000, json.dumps([SNAP])), (1001, json.dumps(change(1, "0.45", "7", "0.45", "0.6"))), (1002, json.dumps(change(4, "0.45", "7", "0.45", "0.6")))]),
              ("fresh", "U"), ("raw", [(1003, json.dumps(change(9, "0.45", "7", "0.45", "0.6")))]), ("asked", SNAP, 1004), ("stop",)):
        i.put(x)
    rec.book_process(i, o, tmp_path, "1")
    assert o.get() == ("jumps", ["U"])
    k, stat, notes = o.get()
    assert k == "minute" and stat[0] == 5 and [n[3] for n in notes] == [2] and o.empty()
    db = connect(str(tmp_path / "*" / "*"))
    assert db.execute("select count(*) filter (kind = 1 and src = 1), count(*) filter (kind = 0) from book").fetchone() == (2, 3)
