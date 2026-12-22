"""Market choice of the recorder's `finance` mode."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rn1bot.finance import HL_COIN, STOCKS, TICKER, parse_question as P
from rn1bot.recorder import finance_rows


def test_questions_of_every_kind():
    assert P("Will WTI Crude Oil (WTI) hit (HIGH) $85 in December?") == ("CL", "hit_high", 85.0)
    assert P("Will Gold (XAUUSD) hit (LOW) $3,450.50 Week of December 21 2026?") == ("XAU", "hit_low", 3450.5)
    assert P("Will NVIDIA reach $264 in April?") == ("NVDA", "hit_high", 264.0)
    assert P("Will Tesla dip to $300 in December?") == ("TSLA", "hit_low", 300.0)
    assert P("S&P 500 (SPY) closes above $725 on December 9?") == ("SPY", "above", 725.0)
    assert P("Will Apple (AAPL) close above $265 on April 27?") == ("AAPL", "above", 265.0)
    assert P("Will NVIDIA (NVDA) finish week of December 21 above $135?") == ("NVDA", "above", 135.0)
    assert P("S&P 500 (SPX) Up or Down on April 27?") == ("SPX", "updown", None)


def test_other_markets_are_left_out():
    for q in ("S&P 500 (SPX) Opens Up or Down on April 27?", "Gold Up or Down - October 22, 6:15PM-6:30PM ET", "Will NVIDIA (NVDA) beat quarterly earnings?",
              "Will SpaceX hit (HIGH) $2T by December 31?", "Will Airbnb, Inc. (ABNB) hit (HIGH) $156 Week of April 27 2026?", "Will Bitcoin reach $90,000 in December?",
              "Will Silver (SI) settle at <$50 in June?", None):
        assert P(q) is None, q


def test_every_asset_has_a_live_price():
    assert set(TICKER.values()) == set(HL_COIN) and set(STOCKS) <= set(HL_COIN)


def test_rows_keep_only_open_two_sided_markets():
    mk = lambda **k: dict(question="Will Natural Gas (NG) hit (LOW) $3.20 in December?", endDate="2027-01-01T04:59:59Z", clobTokenIds='["1","2"]', conditionId="0xAB",
                          acceptingOrders=True, closed=False, outcomes='["Yes","No"]') | k
    now = 1797900000.0
    r = finance_rows([dict(slug="e", markets=[mk(), mk(), mk(conditionId="0x2", closed=True), mk(conditionId="0x3", acceptingOrders=False), mk(conditionId="0x5", clobTokenIds=None), mk(conditionId="0x4", endDate="2026-01-01T00:00:00Z")])], now)
    assert [(x["condition_id"], x["asset"], x["kind"], x["level"], x["event_slug"]) for x in r] == [("0xab", "NATGAS", "hit_low", 3.2, "e")]
