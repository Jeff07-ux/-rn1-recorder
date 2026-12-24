import gzip
import json

from feeds import Options, Writer, binance, bybit, deribit_index, ended_slugs, okx, settlement


def test_binance_trade_keeps_price_size_and_who_was_aggressive():
    m = {"stream": "btcusdt@aggTrade", "data": {"e": "aggTrade", "E": 5, "s": "BTCUSDT", "p": "49320.42", "q": "0.0077", "T": 3, "m": True}}
    assert binance("spot")(m) == [("spot_trades", {"ts": 3, "p": 49320.42, "q": 0.0077, "buy": 0})]
    m["data"]["m"] = False
    assert binance("fut")(m)[0] == ("fut_trades", {"ts": 3, "p": 49320.42, "q": 0.0077, "buy": 1})


def test_binance_liquidation_and_funding():
    m = {"data": {"e": "forceOrder", "E": 9, "o": {"s": "BTCUSDT", "S": "SELL", "q": "0.5", "p": "49000", "ap": "49010", "T": 8}}}
    assert binance("fut")(m) == [("liquidations", {"x": "binance", "ts": 8, "s": "BTCUSDT", "side": "SELL", "q": 0.5, "p": 49010.0})]
    m = {"data": {"e": "markPriceUpdate", "E": 9, "p": "49295.9", "i": "49315.4", "r": "0.00006288", "T": 77}}
    assert binance("fut")(m) == [("funding", {"x": "binance", "ts": 9, "mark": 49295.9, "index": 49315.4, "rate": 0.00006288, "next": 77})]


def test_bybit_liquidation_and_ticker_that_only_sends_changes():
    h = bybit()
    m = {"topic": "allLiquidation.BTCUSDT", "ts": 1, "data": [{"T": 2, "s": "BTCUSDT", "S": "Sell", "v": "0.1", "p": "49000"}]}
    assert h(m) == [("liquidations", {"x": "bybit", "ts": 2, "s": "BTCUSDT", "side": "Sell", "q": 0.1, "p": 49000.0})]
    first = h({"topic": "tickers.BTCUSDT", "ts": 1000, "data": {"markPrice": "10", "indexPrice": "11", "openInterest": "5", "fundingRate": "0.0001", "nextFundingTime": "9"}})
    assert first == [("funding", {"x": "bybit", "ts": 1000, "mark": 10.0, "index": 11.0, "rate": 0.0001, "next": 9, "oi": 5.0})]
    assert h({"topic": "tickers.BTCUSDT", "ts": 1300, "data": {"markPrice": "12"}}) == []            # at most one a second
    assert h({"topic": "tickers.BTCUSDT", "ts": 2100, "data": {"openInterest": "6"}})[0][1]["mark"] == 12.0


def test_okx_keeps_bitcoin_liquidations_only():
    d = lambda i: {"instId": i, "details": [{"side": "sell", "posSide": "long", "bkPx": "49000", "sz": "3", "ts": "7"}]}
    m = {"arg": {"channel": "liquidation-orders"}, "data": [d("BTC-USDT-SWAP"), d("DOGE-USDT-SWAP")]}
    assert okx(m) == [("liquidations", {"x": "okx", "ts": 7, "s": "BTC-USDT-SWAP", "side": "sell", "pos": "long", "q": 3.0, "p": 49000.0})]
    assert okx({"event": "subscribe"}) == []


def test_deribit_volatility_index():
    m = {"params": {"channel": "deribit_volatility_index.btc_usd", "data": {"timestamp": 4, "volatility": 62.93}}}
    assert deribit_index(m) == [("dvol", {"ts": 4, "v": 62.93})]


def test_options_write_only_near_expiries_that_changed():
    o = Options()
    now = 1798156800.0                                                # 25 Dec 2026
    near, far = "BTC-1JAN27-50000-C", "BTC-24SEP27-64000-P"
    o.see({"params": {"channel": "markprice.options.btc_usd", "data": [{"timestamp": 1, "iv": .59, "instrument_name": near, "mark_price": .02}, {"timestamp": 1, "iv": .54, "instrument_name": far, "mark_price": .3}]}})
    assert o.take(now) == [[near, .59, .02]] and o.take(now) == []
    o.see({"params": {"channel": "markprice.options.btc_usd", "data": [{"timestamp": 2, "iv": .60, "instrument_name": near, "mark_price": .02}]}})
    assert o.take(now) == [[near, .60, .02]]


def test_settlement_price_only_when_published():
    ev = {"slug": "btc-updown-5m-1", "eventMetadata": {"priceToBeat": 1.5, "finalPrice": 2.5}, "markets": [{"outcomePrices": '["1", "0"]', "closedTime": "x"}]}
    assert settlement(ev) == {"slug": "btc-updown-5m-1", "start": 1.5, "end": 2.5, "outcome": ["1", "0"], "closed": "x"}
    assert settlement({**ev, "eventMetadata": {"priceToBeat": 1.5}}) is None and settlement({**ev, "eventMetadata": None}) is None


def test_ended_markets_are_asked_for():
    s = ended_slugs(1798156800 + 30)
    assert "btc-updown-5m-1798156500" in s and "btc-updown-15m-1798155900" in s and "btc-updown-5m-1798156800" not in s


def test_files_change_with_the_hour_and_are_readable_after_closing(tmp_path):
    w = Writer(tmp_path)
    w.put("funding", {"a": 1}, now=1798156799.0)
    w.put("funding", {"a": 2}, now=1798156801.0)
    assert [json.loads(x) for x in gzip.open(tmp_path / "20261224/23_funding.jsonl.gz", "rt")] == [{"rt": 1798156799.0, "a": 1}]
    w.close()
    assert json.loads(gzip.open(tmp_path / "20261225/00_funding.jsonl.gz", "rt").read())["a"] == 2


def test_a_quiet_stream_also_closes_its_old_hour(tmp_path):
    w = Writer(tmp_path)
    w.put("liquidations", {"a": 1}, now=1798156799.0)
    w.put("spot_trades", {"a": 2}, now=1798156801.0)
    assert ("20261224", "23") not in {k[:2] for k in w.files}
