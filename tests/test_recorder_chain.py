import pyarrow.parquet as pq

from rn1bot.chain_rec import ChainCollector, decode_ctf_leg, decode_order_filled
from rn1bot.recorder import BookWriter


def test_book_writer_schema_and_state_validity(tmp_path):
    bw = BookWriter(tmp_path, window=1.0)
    # 1. Initial snapshot sets depth_known=True
    bw.add(100.0, {
        "event_type": "book", "asset_id": "tokA", "timestamp": "100000",
        "bids": [{"price": "0.50", "size": "10"}], "asks": [{"price": "0.52", "size": "12"}],
    }, recv_ts_ns=100_000_000_123, recv_mono_ns=5000, source_conn_id="run1:s1:1")

    # 2. Continuous delta seq=1 -> book_state_valid=True, size_before=10, delta_size=5
    bw.add(100.1, {
        "event_type": "price_change", "timestamp": "100100",
        "price_changes": [{"asset_id": "tokA", "side": "BUY", "price": "0.50", "size": "15", "best_bid": "0.50", "best_ask": "0.52", "seq": "1"}],
    }, recv_ts_ns=100_100_000_456, recv_mono_ns=6000, source_conn_id="run1:s1:1")

    # 3. Sequence jump seq=3 -> invalidates depth_known
    bw.add(100.2, {
        "event_type": "price_change", "timestamp": "100200",
        "price_changes": [{"asset_id": "tokA", "side": "BUY", "price": "0.50", "size": "20", "best_bid": "0.50", "best_ask": "0.52", "seq": "3"}],
    }, recv_ts_ns=100_200_000_789, recv_mono_ns=7000, source_conn_id="run1:s1:1")

    # 4. Trade print captures transaction_hash
    bw.add(100.3, {
        "event_type": "last_trade_price", "asset_id": "tokA", "timestamp": "100300",
        "side": "SELL", "price": "0.50", "size": "5", "transaction_hash": "0xabc123",
    }, recv_ts_ns=100_300_000_000, recv_mono_ns=8000, source_conn_id="run1:s1:1")

    bw.flush(wait=True)
    parts = list(tmp_path.glob("*/*_book_*.parquet"))
    assert len(parts) == 1
    rows = pq.read_table(parts[0]).to_pylist()
    assert len(rows) == 5

    # Delta seq=1
    d1 = rows[2]
    assert d1["book_state_valid"] is True
    assert d1["size_before"] == 10.0
    assert d1["delta_size"] == 5.0
    assert d1["recv_ts_ns"] == 100_100_000_456
    assert d1["recv_mono_ns"] == 6000
    assert d1["price_e6"] == 500_000

    # Delta seq=3 (after jump)
    d2 = rows[3]
    assert d2["book_state_valid"] is False

    # Trade print
    tr = rows[4]
    assert tr["kind"] == 2
    assert tr["tx_hash"] == "0xabc123"
    assert tr["ingest_event_id"].endswith(":4")


def test_chain_decoders_and_filter():
    w = [0, 12345, 200000, 100000, 50]
    data = "0x" + "".join(x.to_bytes(32, "big").hex() for x in w)
    fill_log = {
        "blockNumber": "0x10", "transactionHash": "0xTX1", "logIndex": "0x2",
        "topics": [
            "0xd543adfd945773f1a62f74f0ee55a5e3b9b1a28262980ba90b1a89f2ea84d8ee",
            "0x" + "11" * 32,
            "0x" + "00" * 12 + "aa" * 20,
            "0x" + "00" * 12 + "bb" * 20,
        ],
        "data": data,
    }
    f = decode_order_filled(fill_log, 123.4)
    assert f["maker"] == "0x" + "aa" * 20
    assert f["taker"] == "0x" + "bb" * 20
    assert f["taker_asset"] == "12345"
    assert f["tx"] == "0xtx1"

    split_log = {
        "blockNumber": "0x10", "transactionHash": "0xTX2", "logIndex": "0x3",
        "topics": [
            "0x2e6bb91f8cbcda0c93623c54d0403a43514fabc40084ec96b6d5379a74786298",
            "0x" + "00" * 12 + "cc" * 20,
            "0x" + "00" * 32,
            "0x" + "22" * 32,
        ],
        "data": "0x" + (500_000).to_bytes(32, "big").hex(),
    }
    leg = decode_ctf_leg(split_log, 123.5)
    assert leg["kind"] == "SPLIT"
    assert leg["wallet"] == "0x" + "cc" * 20
    assert leg["cond"] == "0x" + "22" * 32
    assert leg["amount"] == 500_000

    c = ChainCollector(["http://unused"])
    assert c._mark_seen(("0xtx1", 2)) is True
    assert c._mark_seen(("0xtx1", 2)) is False
