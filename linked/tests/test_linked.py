"""Pair finder of B2: which market forces which."""
from gaps.linked import find_pairs, parse_deadline, parse_price

BIN = ('This market will immediately resolve to "Yes" if any Binance 1 minute candle for BTC/USDT during the {w} (12:00 AM ET to 11:59 PM ET), has a final High price equal to or '
       'greater than the price specified in the title. Otherwise, this market will resolve to "No."')
YEAR = ('This market will resolve to "Yes" if any Binance 1 minute candle for Bitcoin (BTC/USDT) between the creation of this market through 11:59 PM ET on the last day of the year specified '
        'in the title has a final "High" price equal to or greater than the price specified in the title. Otherwise, this market will resolve to "No”. Price action before this market\'s creation will not be considered.')
NOON = ('This market will resolve to "Yes" if the Binance 1 minute candle for BTC/USDT closing at 12:00 in the ET timezone (noon) on the date specified in the title has a final "Close" price '
        'higher than the price specified in the title. Otherwise, this market will resolve to "No".')
S = "https://www.binance.com/en/trade/BTC_USDT"


def m(i, q, desc="x", event=None, end="2027-01-01T05:00:00Z", start="2026-12-01T05:00:00Z", src="", sport=False, created=None):
    return dict(id=str(i), event=str(event or i), title="", q=q, desc=desc, end=end, start=start, created=created or start, src=src, sport=sport)


def pairs(*ms):
    return {(p["a"]["id"], p["b"]["id"]): p for p in find_pairs(list(ms))}


def test_deadlines():
    assert parse_deadline("Will X launch a token by June 30, 2027?", "2027-07-01T04:00:00Z") == ("will x launch a token #", (2027, 6, 30))
    assert parse_deadline("Will X run before 2028?", "2028-01-01T04:59:00Z") == ("will x run #", (2027, 12, 31))
    assert parse_deadline("Will X launch by December 31?", "2027-01-01T04:59:00Z")[1] == (2026, 12, 31)
    assert parse_deadline("Will X be the next leader by June 30, 2027?", "2027-07-01T04:00:00Z") is None
    assert parse_deadline("Will X be the largest company on December 31?", "2027-01-01T04:59:00Z") is None


def test_earlier_deadline_forces_the_later_one():
    t = "Resolves Yes if X launches a token by {}, 11:59 PM ET."
    a, b = m(1, "Will X launch a token by December 31, 2026?", t.format("December 31, 2026")), m(2, "Will X launch a token by June 30, 2027?", t.format("June 30, 2027"), end="2027-07-01T04:00:00Z")
    p = pairs(a, b)
    assert list(p) == [("1", "2")] and p["1", "2"]["label"] == "SAFE" and p["1", "2"]["kind"] == "deadline"


def test_other_wording_is_unsure_or_reject():
    a, b = m(1, "Will X launch a token by December 31, 2026?", "Yes if X launches a tradable token by December 31, 2026. A testnet does not count."), \
        m(2, "Will X launch a token by June 30, 2027?", "Yes if X launches a tradable token by June 30, 2027. A locked token does not count.", end="2027-07-01T04:00:00Z")
    assert pairs(a, b)["1", "2"]["label"] == "UNSURE"
    b["desc"] = "Something completely different about companies, their shares and court cases in Europe."
    assert pairs(a, b)["1", "2"]["label"] == "REJECT"


def test_same_event_is_skipped():
    assert not pairs(m(1, "Will X launch a token by December 31, 2026?", event=9), m(2, "Will X launch a token by June 30, 2027?", event=9))


def test_a_later_created_market_that_ignores_earlier_facts_is_unsure():
    t = "Resolves Yes if X resigns between market creation and {}."
    a = m(1, "Will X resign by December 31, 2026?", t.format("December 31, 2026"), start="2026-06-01T00:00:00Z")
    b = m(2, "Will X resign by June 30, 2027?", t.format("June 30, 2027"), end="2027-07-01T04:00:00Z", start="2026-12-20T00:00:00Z")
    assert pairs(a, b)["1", "2"]["label"] == "UNSURE"


def test_price_questions():
    p = parse_price(m(1, "Will Bitcoin reach $60,000 December 21-27?", BIN, src=S))
    assert (p["asset"], p["up"], p["level"], p["from"][:10], p["to"][:10]) == ("bitcoin", True, 60000.0, "2026-12-21", "2026-12-27")
    p = parse_price(m(1, "Will Apple (AAPL) hit (LOW) $336 Week of December 21 2026?", "x"))
    assert (p["asset"], p["up"], p["level"], p["from"][:10], p["to"][:10]) == ("apple (aapl)", False, 336.0, "2026-12-21", "2026-12-27")
    assert parse_price(m(1, "Will Bitcoin hit $150k by December 31, 2026?", BIN))["level"] == 150000.0
    assert parse_price(m(1, "Will Bitcoin dip to $40,000 in December?", BIN))["to"][:10] == "2026-12-31"


def test_day_inside_month_inside_year_and_the_closest_level():
    day = m(1, "Will Bitcoin reach $60,000 on December 24?", BIN, src=S, start="2026-12-24T05:00:00Z", end="2026-12-25T05:00:00Z")
    month = m(2, "Will Bitcoin reach $60,000 in December?", BIN, src=S)
    lower = m(3, "Will Bitcoin reach $55,000 in December?", BIN, src=S, event=2)
    year = m(4, "Will Bitcoin reach $60,000 by December 31, 2026?", YEAR, src=S, start="2026-06-08T00:00:00Z")
    p = pairs(day, month, lower, year)
    assert {k for k in p} == {("1", "2"), ("1", "4"), ("2", "4"), ("3", "4")} - {("3", "4")}
    assert {x["label"] for x in p.values()} == {"SAFE"}


def test_year_market_created_inside_the_window_is_not_safe():
    month = m(2, "Will Bitcoin reach $60,000 in December?", BIN, src=S)
    year = m(4, "Will Bitcoin reach $60,000 by December 31, 2026?", YEAR, src=S, start="2026-12-10T00:00:00Z")
    assert pairs(month, year)["2", "4"]["label"] == "UNSURE"


def test_noon_price_forces_the_high_of_that_day():
    noon = m(1, "Will the price of Bitcoin be above $60,000 on December 24?", NOON, src=S, start="2026-12-17T17:00:00Z", end="2026-12-24T17:00:00Z")
    month = m(2, "Will Bitcoin reach $60,000 in December?", BIN, src=S)
    p = pairs(noon, month)
    assert p["1", "2"]["label"] == "SAFE" and p["1", "2"]["kind"] == "price"


def test_dip_works_the_other_way():
    a, b = m(1, "Will Bitcoin dip to $40,000 on December 24?", BIN.replace("High", "Low").replace("greater", "lower"), src=S), \
        m(2, "Will Bitcoin dip to $45,000 in December?", BIN.replace("High", "Low").replace("greater", "lower"), src=S)
    assert list(pairs(a, b)) == [("1", "2")]


def test_stages_with_postponement_dates():
    f = "Resolves Yes if the listed team reaches it. If the competition is cancelled, postponed after {}, this market will resolve to No."
    fin = m(1, "Will Paris Saint-Germain reach the 2027 UEFA Champions League final?", f.format("June 19, 2027"), sport=True)
    semi = m(2, "Will Paris Saint-Germain reach the 2027 UEFA Champions League semifinal?", f.format("May 20, 2027"), sport=True)
    win = m(3, "Will Paris Saint-Germain win the 2026-27 UEFA Champions League?", f.format("June 19, 2027"), sport=True)
    other = m(4, "Will Arsenal reach the 2027 UEFA Champions League semifinal?", f.format("May 20, 2027"), sport=True)
    p = pairs(fin, semi, win, other)
    assert set(p) == {("1", "2"), ("3", "1")}
    assert p["1", "2"]["label"] == "UNSURE" and p["3", "1"]["label"] == "SAFE"


def test_numbers_and_places():
    a, b = m(1, "Will Boston Celtics win 50+ games in the 2026-27 NBA regular season?", "50 or more wins.", sport=True), m(2, "Will Boston Celtics win 40+ games in the 2026-27 NBA regular season?", "40 or more wins.", sport=True)
    assert list(pairs(a, b)) == [("1", "2")]
    a, b = m(1, "Will Arsenal finish in the top 2 of the 2026-27 English Premier League season?", "Top 2.", sport=True), m(2, "Will Arsenal finish in the top 4 of the 2026-27 English Premier League season?", "Top 4.", sport=True)
    assert list(pairs(a, b)) == [("1", "2")]


def test_a_possible_half_result_is_unsure():
    t = "Yes if so by {}. If it cannot be determined, this market will resolve 50-50."
    p = pairs(m(1, "Will X launch a token by December 31, 2026?", t.format("December 31, 2026")), m(2, "Will X launch a token by June 30, 2027?", t.format("June 30, 2027"), end="2027-07-01T04:00:00Z"))
    assert p["1", "2"]["label"] == "UNSURE"


def test_missing_year_is_the_last_one_before_the_end_date():
    # Real case: "by December 31?" with an end date of 5 January 2027 means 2026, not 2027.
    assert parse_deadline("Will X launch by December 31?", "2027-01-05T04:59:00Z")[1] == (2026, 12, 31)
    p = parse_price(m(1, "Will Stripe's valuation hit (HIGH) $300B by December 31?", end="2027-01-05T04:59:00Z"))
    assert p["to"] == "2026-12-31"
    a = m(1, "Will Stripe's valuation hit (HIGH) $300B by December 31?", "t", end="2027-01-05T04:59:00Z")
    b = m(2, "Will Stripe's valuation hit (HIGH) $300B by June 30, 2027?", "t", end="2027-07-01T04:59:00Z")
    assert list(pairs(a, b)) == [("1", "2")]
    assert parse_price(m(1, "Will Bitcoin reach $60,000 in December?", end="2027-01-04T05:00:00Z"))["to"] == "2026-12-31"
    assert parse_price(m(1, "Will Bitcoin reach $60,000 December 28-January 3?", end="2027-01-04T05:00:00Z"))["from"] == "2026-12-28"


def test_a_date_that_does_not_fit_the_end_date_is_left_out():
    assert parse_deadline("Will X launch by June 30?", "2027-12-31T04:00:00Z") is None
    assert parse_deadline("Will X run before 2028?", "2028-11-07T04:00:00Z")[1] == (2027, 12, 31)      # a written year is enough


def test_list_shows_each_rule_text_once(tmp_path):
    from gaps.linked import write_md
    t = "Resolves Yes if the listed country joins by {}, 11:59 PM ET."
    ms = [x for i, c in enumerate(("Iran", "Kuwait", "Qatar")) for x in (m(10 * i + 1, f"Will {c} join by December 31, 2026?", t.format("December 31, 2026")),
                                                                         m(10 * i + 2, f"Will {c} join by June 30, 2027?", t.format("June 30, 2027"), end="2027-07-01T04:00:00Z"))]
    for x in ms:
        x["slug"] = "s"
    write_md(find_pairs(ms), tmp_path / "x.md")
    text = (tmp_path / "x.md").read_text(encoding="utf8")
    assert text.count("Full rule A") == 1 and all(c in text for c in ("Iran", "Kuwait", "Qatar"))
