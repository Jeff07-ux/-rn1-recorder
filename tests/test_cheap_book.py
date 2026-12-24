import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cheap_book as B

RAW = {"bids": [{"price": "0.30", "size": "100"}, {"price": "0.31", "size": "40"}], "asks": [{"price": "0.35", "size": "500"}, {"price": "0.33", "size": "20"}]}
BOOK = B.parse(RAW)


def test_best_price_first_and_no_side_mirrored():
    assert B.offers(BOOK, 0) == [(.33, 20), (.35, 500)]
    assert B.bids(BOOK, 0) == [(.31, 40), (.30, 100)]
    assert B.offers(BOOK, 1) == [(pytest.approx(.69), 40), (pytest.approx(.70), 100)]
    assert B.bids(BOOK, 1) == [(pytest.approx(.67), 20), (pytest.approx(.65), 500)]
    assert B.mid(BOOK) == pytest.approx(.32)
    assert B.mid(B.parse({"bids": RAW["bids"], "asks": [{"price": ".36", "size": "5"}]})) is None      # 5c wide


def test_buy_over_two_offers_with_fee():
    f = B.buy(B.offers(BOOK, 0), 10, .40, .01, 1)
    s2 = (10 - 20 * .33) / .35
    assert f.shares == pytest.approx(20 + s2) and f.usd == pytest.approx(10)
    assert f.fee == pytest.approx(.01 * (20 * .33 * .67 + s2 * .35 * .65)) and f.price == pytest.approx(10 / (20 + s2))


def test_buy_stops_at_limit_and_takes_only_what_is_there():
    assert B.buy([(.36, 50), (.40, 500)], 100, .38, .01, 1).usd == pytest.approx(18)
    assert B.buy([(.36, 50)], 100, .35, .01, 1) is None


def test_too_small():
    assert B.buy([(.33, 15)], 10, .4, .01, 1) is None            # $4.95
    assert B.buy([(.97, 5.2)], 10, .98, .01, 1).usd == pytest.approx(5.044)
    assert B.buy([(.50, 11)], 10, .6, .01, 1, min_shares=30) is None


def test_sell_partly():
    f = B.sell([(.31, 40), (.30, 100)], 200, .01, 1)
    assert f.shares == 140 and f.usd == pytest.approx(42.4)
    assert B.sell([], 10, .01, 1) is None


@pytest.mark.parametrize("raw", [{"bids": [], "asks": []}, {"bids": RAW["bids"], "asks": []}, {"bids": [], "asks": RAW["asks"]}, {}, None,
                                 {"bids": [{"price": ".5", "size": "1"}], "asks": [{"price": ".4", "size": "1"}]}])
def test_broken_books(raw):
    assert B.parse(raw) is None
