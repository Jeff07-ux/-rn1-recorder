import csv, json, sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]
import paper_sets as P
import sets_rule as R

END = datetime(2026, 12, 24, 17, tzinfo=timezone.utc).timestamp()
Q = {"r": "Will the price of Bitcoin be between $40,000 and $42,000 on December 24?", "a": "Will the price of Bitcoin be above $40,000 on December 24?", "b": "Will the price of Bitcoin be above $42,000 on December 24?"}
T = END - 30000


def event(ids):
    return dict(markets=[dict(conditionId=i.upper(), question=Q[i], clobTokenIds=json.dumps([i + "Y", i + "N"]), endDate="2026-12-24T17:00:00Z", feeSchedule=dict(rate=0.), closed=False) for i in ids])


LIST = R.parse(event("ab"), "bitcoin") + R.parse(event("r"), "bitcoin")


def bot(d, now=T):
    b = P.Bot(d, None, now, seed=1)
    b.refresh(now, LIST)
    return b


def book(tok, bids=(), asks=()):
    f = lambda v: [dict(price=str(p), size=str(s)) for p, s in v]
    return dict(event_type="book", asset_id=tok, bids=f(bids), asks=f(asks))


def last(tok, side, p, t=T):
    return dict(event_type="last_trade_price", asset_id=tok, side=side, price=str(p), size="10", timestamp=str(int(t * 1000)))


def begin(b, t=T):
    b.message(book("rY", asks=[(.30, 50)]), t), b.message(book("aY", bids=[(.72, 50)]), t), b.message(book("bY", asks=[(.45, 50)]), t)
    b.message(last("rY", "BUY", .30), t), b.message(last("aY", "SELL", .72), t), b.message(last("bN", "SELL", .60), t)


def test_next_noon_in_new_york():
    u = lambda *x: datetime(*x, tzinfo=timezone.utc).timestamp()
    f = lambda *x: [str(d) for d in P.noons(u(*x))]
    assert f(2026, 12, 24, 16, 0) == ["2026-12-24"]
    assert f(2026, 12, 24, 16, 55) == ["2026-12-24", "2026-12-25"]
    assert f(2026, 12, 24, 17, 0) == ["2026-12-25"]
    assert f(2026, 12, 25, 3, 0) == ["2026-12-25"]
    assert f(2027, 2, 9, 12, 0) == ["2027-02-09"] and f(2027, 2, 9, 18, 0) == []             # last day of the test
    assert datetime.fromtimestamp(P.UNTIL, timezone.utc) == datetime(2027, 2, 10, 17, tzinfo=timezone.utc)


def test_messages_become_books_trades_and_a_purchase(tmp_path):
    b = bot(tmp_path)
    begin(b), b.second(T + .5)
    assert b.e.last == {("r", 0): (int(T), .30), ("a", 1): (int(T), pytest.approx(.28)), ("b", 0): (int(T), pytest.approx(.40))}
    b.message(dict(event_type="price_change", price_changes=[dict(asset_id="bY", side="SELL", price="0.45", size="0"), dict(asset_id="bN", side="BUY", price="0.55", size="0"), dict(asset_id="bY", side="SELL", price="0.40", size="7")]), T)
    assert b.e.books["b"].a == {.40: 7.}
    for k in range(1, 4):
        b.second(T + k)
    x = b.e.acc["A"]["sets"][0]
    assert x["sh"] == [20, 20, 7] and not b.e.acc["B"]["sets"][0]["size"]


def test_one_order_filled_in_pieces_counts_once_at_its_average_price(tmp_path):
    """Polymarket's own trade list, and so the backtest, shows one order with its average price; the stream shows every piece."""
    b = bot(tmp_path)
    for p, n in ((.13, 5.9), (.14, 300), (.15, 171.5)):
        b.message(dict(last("aN", "BUY", p), size=str(n)), T)
    b.message(last("aN", "BUY", .20, T + .4), T + .4), b.message(last("aY", "BUY", .80, T + .4), T + .4)
    b.e.spots["bitcoin"] = (T, 41000.)
    seen, old = [], b.e.trade
    b.e.trade = lambda t, i, y, p: (seen.append((t, i, y, round(p, 6))), old(t, i, y, p))
    b.second(T + 1)
    assert seen == [(T, "a", 1, round((.13 * 5.9 + .14 * 300 + .15 * 171.5) / 477.4, 6)), (T + .4, "a", 1, .2), (T + .4, "a", 0, .8)]
    assert b.e.last["a", 1] == (int(T), .2) and b.stat["trades"] == 3
    b.second(T + 2)
    assert len(seen) == 3


def test_other_messages_are_ignored(tmp_path):
    b = bot(tmp_path)
    for x in (dict(event_type="book", asset_id="zz", bids=[], asks=[]), dict(event_type="tick_size_change", asset_id="rY"), last("zz", "BUY", .5), dict(event_type="price_change", price_changes=[dict(asset_id="zz", side="BUY", price="1", size="1")]), {}):
        b.message(x, T)
    assert not b.e.last


def test_restart_between_first_and_second_side_keeps_the_deadline(tmp_path):
    b = bot(tmp_path)
    begin(b), b.second(T + 1), b.second(T + 2), b.second(T + 3), b.balance(T + 3), b.save()
    old = json.loads(json.dumps(b.e.acc))
    b.message(last("rY", "BUY", .2), T + 5), b.balance(T + 5)                      # work after the last save is lost, its lines too
    b = bot(tmp_path, T + 100)
    assert b.e.acc == old and b.e.acc["A"]["sets"][0]["until"] == int(T) + 14400 and b.meta["bad"] >= 97
    assert not b.e.books["b"].ok
    b.message(book("bY", asks=[(.41, 50)]), T + 101), b.second(T + 102), b.second(T + 103)
    assert b.e.acc["A"]["sets"][0]["state"] == "hold"
    b.save()
    L = list(csv.DictReader((tmp_path / "log.csv").open(encoding="utf-8")))
    assert [x["bet"][:3] for x in L if x["account"] == "A"] == ["Yes", "No ", "Yes"] and len(list(csv.DictReader((tmp_path / "balance.csv").open()))) == 4


def test_payout_uses_final_results_and_survives_a_new_day(tmp_path):
    b = bot(tmp_path)
    begin(b), b.message(book("bY", asks=[(.40, 50)]), T), b.second(T + 1), b.second(T + 2), b.second(T + 3)
    assert b.due(END - 1) == [] and b.due(END + 60) == ["a", "b", "r"]
    nxt = [dict(m, id=m["id"] + "2", toks=[t + "2" for t in m["toks"]], end=END + 86400) for m in LIST]
    assert b.refresh(END + 30, nxt)
    assert b.live(END + 30) == sorted(t + "2" for m in LIST for t in m["toks"])
    b.second(END + 31), b.second(END + 32)
    b.pay(END + 700, {"r": 0., "a": 1.})
    assert b.due(END + 701) == ["b"]
    b.pay(END + 900, {"b": 1.})
    a = b.e.acc["A"]
    assert not a["sets"] and a["cash"] == pytest.approx(500 + 20 * .02) and b.due(END + 901) == []
    b.refresh(END + 1000, nxt)
    assert "r" not in b.e.M


def test_results_only_when_final():
    w = P.Web()
    w.get = lambda url, **k: [dict(conditionId="0xA", closed=True, outcomePrices='["1", "0"]'), dict(conditionId="0xB", closed=False, outcomePrices='["1", "0"]'), dict(conditionId="0xC", closed=True, outcomePrices='["0.97", "0.03"]')]
    assert w.results(["0xa", "0xb", "0xc"]) == {"0xa": 1.}


def test_empty_list_keeps_the_old_markets(tmp_path):
    b = bot(tmp_path)
    assert b.refresh(T + 1, []) is False and len(b.e.M) == 3 and b.refresh(T + 2, LIST) is False


def test_time_without_prices_is_counted_as_missing(tmp_path):
    b = bot(tmp_path)
    begin(b)
    for k in range(1, 11):
        for c in R.COINS:
            b.e.spots[c] = (T + k, 41000.)
        b.second(T + k)
    b.lost()
    for k in range(11, 16):
        b.second(T + k)
    assert (b.meta["good"], b.meta["bad"]) == (10, 5)


def test_a_failed_job_is_tried_again_soon(tmp_path, monkeypatch):
    import asyncio
    slept, calls = [], []

    async def sleep(s):
        slept.append(s)
        if len(slept) == 3:
            raise asyncio.CancelledError
    monkeypatch.setattr(P.asyncio, "sleep", sleep)

    async def job():
        calls.append(1)
        if len(calls) == 1:
            raise OSError("down")
    with pytest.raises(asyncio.CancelledError):
        asyncio.run(bot(tmp_path).every(300, job))
    assert slept == [15, 300, 300] and len(calls) == 3
