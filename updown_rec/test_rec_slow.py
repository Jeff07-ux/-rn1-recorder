import calendar

import rec_slow


def test_slow_markets_open_at_the_right_time_and_the_next_one_joins_early():
    at = lambda h, m: calendar.timegm((2026, 12, 27, h, m, 0))
    s = rec_slow.slugs(at(12, 30), ["btc"])
    assert {(k, o) for _, k, o, _ in s.values()} == {("1h", at(12, 0)), ("4h", at(9, 0)), ("1d", at(17, 0) - 86400)}
    assert f"btc-updown-4h-{at(13, 0)}" in rec_slow.slugs(at(12, 58), ["btc"])
