import pytest
from weather_ms import fast as f

def test_clock_correction_uses_the_answer_with_the_shortest_round_trip():
    assert f.best([(3868.4, 4211), (1789.2, 80), (1786.9, 71)]) == 1786.9

def test_offset_between_two_measurements_is_interpolated():
    C = [(100., 1000.), (200., 2000.)]; assert f.true_ms(150., C) == pytest.approx(150_000 + 1500) and f.true_ms(50., C) == 51_000 and f.true_ms(300., C) == 302_000

def test_price_change_becomes_small_rows_for_our_tokens_only():
    e = dict(event_type='price_change', timestamp='123', price_changes=[dict(asset_id='a', price='0.4', size='10', side='BUY', best_bid='0.4', best_ask='0.45'), dict(asset_id='x', price='0.4', size='1', side='BUY', best_bid='0.1', best_ask='0.2')])
    assert f.slim(e, {'a'}) == [['c', 123, 'a', .4, .45, .4, 10., 'BUY']]
    assert f.slim(dict(event_type='book', timestamp='5', asset_id='a', bids=[dict(price='0.1', size='5'), dict(price='0.3', size='6')], asks=[dict(price='0.5', size='7')]), {'a'}) == [['b', 5, 'a', .3, .5, 6., 7.]]
    assert f.slim(dict(event_type='last_trade_price', timestamp='6', asset_id='a', price='0.3', size='9', side='SELL'), {'a'}) == [['t', 6, 'a', .3, 9., 'SELL']] and f.slim(dict(event_type='new_market'), {'a'}) == []

def test_report_time_and_station_from_text():
    assert f.head('METAR KORD 251651Z 25017G26KT') == f.head('KORD 251651Z 25017G26KT') == 'KORD 251651' and f.head('SPECI KORD 251734Z X') == 'KORD 251734'

def test_only_changes_of_the_best_prices_are_kept():
    L = {}; row = lambda b, a: ['c', 1, 'a', b, a, .1, 5., 'BUY']
    assert [f.fresh(row(*x), L) for x in ((.4, .5), (.4, .5), (.41, .5), (.4, .5))] == [True, False, True, True] and f.fresh(['t', 1, 'a', .4, 1., 'SELL'], L) and f.fresh(['t', 1, 'a', .4, 1., 'SELL'], L)

def test_rows_reach_the_disk_in_one_batch(tmp_path):
    x = f.Fast(tmp_path, 'A'); [x.put('px', 10., i) for i in range(3)]; x.put('px', 3700., 9); assert not list(tmp_path.glob('*/*')); x.flush(); x.put('px', 11., 7); x.flush()
    import gzip; assert {p.name: len(gzip.open(p, 'rt').read().splitlines()) for p in tmp_path.glob('*/*')} == {'00_wxms_A.jsonl.gz': 4, '01_wxms_A.jsonl.gz': 1}
import pytest
from weather_ms import react as r

def test_dead_brackets_are_those_newly_below_the_highest_report():
    B = {'a': (None, 49), 'b': (50, 51), 'c': (52, 53), 'd': (54, None)}
    assert r.dead(B, None, 50) == ['a'] and r.dead(B, 50, 52) == ['b'] and r.dead(B, 50, 51) == [] and r.dead(B, 52, 50) == [] and r.dead(B, 49, 60) == ['a', 'b', 'c']

def test_quote_at_a_moment_is_the_last_one_before_it():
    Q = [(100, .3, .4), (200, .1, .2)]; assert r.quote(Q, 199) == (.3, .4) and r.quote(Q, 200) == (.1, .2) and r.quote(Q, 50) is None

def test_time_until_the_bid_is_gone():
    Q = [(100, .3, .4), (250, .2, .4), (900, .01, .02), (950, None, .02)]; assert r.gone(Q, 200, .02) == 700 and r.gone(Q, 920, .02) == 0 and r.gone(Q[:2], 200, .02) is None

def test_first_move_is_measured_against_the_mid_before():
    Q = [(0, .30, .32), (500, .31, .33), (800, .36, .38)]; assert r.moved(Q, 400, 2000, .03) == 400 and r.moved(Q, 400, 300, .03) is None

def test_routine_reports_only():
    assert r.routine('METAR KORD 251651Z X') and not r.routine('SPECI KORD 251734Z X')

def test_book_gives_best_prices_with_their_sizes():
    k = f.Books({'a'}); lv = lambda *x: [dict(price=p, size=s) for p, s in x]
    assert k.apply(dict(event_type='book', timestamp='5', asset_id='a', bids=lv(('0.1', '5'), ('0.3', '6')), asks=lv(('0.5', '7'), ('0.6', '9')))) == [['q', 5, 'a', .3, .5, 6., 7.]]
    ch = lambda ts, *c: dict(event_type='price_change', timestamp=ts, price_changes=[dict(asset_id=t, price=p, size=s, side=d) for t, p, s, d in c])
    assert k.apply(ch('6', ('a', '0.3', '0', 'BUY'), ('x', '0.9', '1', 'BUY'))) == [['q', 6, 'a', .1, .5, 5., 7.]] and k.apply(ch('7', ('a', '0.6', '1', 'SELL'))) == []
    assert k.apply(ch('8', ('a', '0.5', '2', 'SELL'))) == [['q', 8, 'a', .1, .5, 5., 2.]]
    assert k.apply(ch('9', ('a', '0.1', '0', 'BUY'))) == [['q', 9, 'a', None, .5, None, 2.]]

def test_report_day_is_found_across_midnight_and_new_year():
    from datetime import datetime, timezone; U = lambda *a: datetime(*a, tzinfo=timezone.utc).timestamp()
    assert r.observed('KORD 312351', U(2027, 1, 1, 0, 1) * 1000) == U(2026, 12, 31, 23, 51) and r.observed('KORD 251751', U(2026, 12, 25, 17, 53) * 1000) == U(2026, 12, 25, 17, 51)

def test_every_run_is_corrected_with_its_own_clock(tmp_path):
    x = f.Fast(tmp_path, 'A'); x.put('clock', 1000., [500., 10.]); x.put('px', 1001., ['t', 1, 'a', .1, 1., 'BUY']); x.flush(); y = f.Fast(tmp_path, 'B'); y.put('clock', 1000., [-500., 10.]); y.put('px', 1001., ['t', 1, 'a', .1, 1., 'BUY']); y.flush()
    L, info = r.load(tmp_path); assert [z[1] for z in L if z[0] == 'px'] == [1_000_500., 1_001_500.] and set(info) == {'A', 'B'}

def test_a_run_without_clock_answers_is_marked(tmp_path):
    x = f.Fast(tmp_path, 'A'); x.put('px', 1001., ['t', 1, 'a', .1, 1., 'BUY']); x.flush(); L, info = r.load(tmp_path); assert L[0][1] == 1_001_000. and info['A']['checks'] == 0
