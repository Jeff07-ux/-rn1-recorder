import json

import pytest

import scan


def mk(id, typ, outs, line=None, title='', q='', game=1, start='2026-12-25 20:00:00+00'):
    return {'id': str(id), 'sportsMarketType': typ, 'outcomes': json.dumps(outs), 'line': line,
            'groupItemTitle': title, 'question': q, 'gameStartTime': start,
            'events': [{'gameId': game, 'slug': f'g{game}', 'title': f'Game {game}'}]}


def rels(ms):
    return {(r.kind, tuple(m['id'] for m in r.markets)) for r in scan.relations(ms)}


def test_bigger_spread_implies_smaller_spread_and_win():
    ms = [mk(1, 'moneyline', ['X', 'Y']), mk(2, 'spreads', ['X', 'Y'], -2.5), mk(3, 'spreads', ['X', 'Y'], -6.5)]
    assert rels(ms) == {('implication', ('3', '2')), ('implication', ('3', '1')), ('implication', ('2', '1'))}


def test_opposite_teams_are_exclusive():
    ms = [mk(1, 'spreads', ['X', 'Y'], -1.5), mk(2, 'spreads', ['Y', 'X'], -3.5)]
    assert rels(ms) == {('exclusivity', ('1', '2'))}


def test_higher_total_implies_lower_total():
    ms = [mk(1, 'totals', ['Over', 'Under'], 2.5, q='X vs Y: O/U 2.5'), mk(2, 'totals', ['Over', 'Under'], 4.5, q='X vs Y: O/U 4.5')]
    assert rels(ms) == {('implication', ('2', '1'))}


def test_different_total_units_are_not_related():
    ms = [mk(1, 'totals', ['Over', 'Under'], 2.5, q='X vs Y: O/U 2.5'), mk(2, 'totals', ['Over', 'Under'], 4.5, q='X vs Y: O/U 4.5 Rounds')]
    assert rels(ms) == set()


def test_win_by_more_than_t_implies_total_over_t():
    ms = [mk(1, 'spreads', ['X', 'Y'], -2.5), mk(2, 'totals', ['Over', 'Under'], 1.5, q='X vs Y: O/U 1.5'), mk(3, 'totals', ['Over', 'Under'], 3.5, q='X vs Y: O/U 3.5')]
    got = rels(ms)
    assert ('implication', ('1', '2')) in got and ('implication', ('1', '3')) not in got


def test_three_way_result_is_an_event_sum():
    ms = [mk(1, 'moneyline', ['Yes', 'No'], title='X', q='Will X win on d?'),
          mk(2, 'moneyline', ['Yes', 'No'], title='Draw (X vs. Y)', q='Will X vs. Y end in a draw?'),
          mk(3, 'moneyline', ['Yes', 'No'], title='Y', q='Will Y win on d?')]
    got = rels(ms)
    assert ('event_sum', ('1', '2', '3')) in got
    assert sum(k == 'exclusivity' for k, _ in got) == 3


def test_two_of_three_results_is_not_an_event_sum():
    ms = [mk(1, 'moneyline', ['Yes', 'No'], title='X', q='Will X win on d?'), mk(3, 'moneyline', ['Yes', 'No'], title='Y', q='Will Y win on d?')]
    assert rels(ms) == {('exclusivity', ('1', '3'))}


def test_different_games_are_never_related():
    assert rels([mk(1, 'spreads', ['X', 'Y'], -1.5), mk(2, 'spreads', ['Y', 'X'], -3.5, game=2)]) == set()


def test_unclear_team_names_give_no_exclusivity():
    ms = [mk(1, 'moneyline', ['Houston X', 'Y']), mk(2, 'spreads', ['X', 'Y'], -2.5)]
    assert rels(ms) == set()


def test_more_markets_page_joins_its_game_without_game_id():
    a = mk(1, 'spreads', ['X', 'Y'], -1.5, game=None); a['events'][0]['slug'] = 'epl-x-y'
    b = mk(2, 'spreads', ['X', 'Y'], -2.5, game=None); b['events'][0]['slug'] = 'epl-x-y-more-markets'
    assert rels([a, b]) == {('implication', ('2', '1'))}


def test_depth_counts_only_asks_within_five_cents_on_both_sides():
    book = {'yes': [(0.50, 1000), (0.55, 100), (0.60, 9999)], 'no': [(0.52, 500)]}
    assert scan.effective_depth(book) == pytest.approx(500 + 55 + 260)


def caps(**k):
    d = dict(nav=10_000, legs=[('1', 50, 50 / 0.5, 5000), ('2', 48, 100, 5000)], day_used=0, date_used=0, market_used={})
    d.update(k)
    return scan.cap_problem(**d)


def test_basket_inside_all_caps_is_accepted():
    assert caps() is None


@pytest.mark.parametrize('change,word', [
    (dict(legs=[('1', 300, 600, 5000), ('2', 250, 600, 5000)]), 'basket'),
    (dict(market_used={'1': 460}), 'market'),
    (dict(day_used=1950), 'daily'),
    (dict(date_used=2950), 'settlement'),
    (dict(legs=[('1', 50, 100, 499), ('2', 48, 100, 5000)]), 'depth'),
])
def test_each_cap_blocks(change, word):
    assert word in caps(**change)


def test_settled_pnl_uses_real_payouts_and_fees():
    trade = {'legs': [{'market_id': '1', 'side': 'no', 'contracts': 100, 'cost': 40, 'fee': 1.2},
                      {'market_id': '2', 'side': 'yes', 'contracts': 100, 'cost': 55, 'fee': 1.2}]}
    assert scan.realized(trade, {'1': (0, 1), '2': (1, 0)}) == pytest.approx(200 - 97.4)
    assert scan.realized(trade, {'1': (0.5, 0.5), '2': (0.5, 0.5)}) == pytest.approx(100 - 97.4)
    assert scan.realized(trade, {'1': (0, 1)}) is None


def test_payout_only_from_a_finally_resolved_market():
    m = {'closed': True, 'umaResolutionStatus': 'resolved', 'outcomePrices': '["0","1"]'}
    assert scan.payout(m) == (0, 1)
    assert scan.payout({**m, 'closed': False}) is None
    assert scan.payout({**m, 'outcomePrices': '["0.42","0.58"]'}) is None


def test_edge_uses_executable_asks_and_fees():
    ms = [mk(1, 'spreads', ['X', 'Y'], -6.5), mk(2, 'spreads', ['X', 'Y'], -2.5)]
    for m in ms:
        m.update(feesEnabled=True, feeSchedule={'rate': 0.05, 'exponent': 1, 'takerOnly': True})
    books = {'1': {'yes': [(0.55, 900)], 'no': [(0.48, 900)]}, '2': {'yes': [(0.50, 900)], 'no': [(0.52, 900)]}}
    b = scan.evaluate(scan.relations(ms)[0], books, 100)
    assert b.gross_edge == pytest.approx(2.0)
    assert b.fees == pytest.approx(100 * .05 * (.48 * .52 + .25))
    assert b.net_edge < 0


def test_missing_ask_gives_no_basket():
    ms = [mk(1, 'spreads', ['X', 'Y'], -6.5), mk(2, 'spreads', ['X', 'Y'], -2.5)]
    books = {'1': {'yes': [(0.55, 900)], 'no': []}, '2': {'yes': [(0.50, 900)], 'no': []}}
    assert scan.evaluate(scan.relations(ms)[0], books, 100) is None


def test_no_live_code_is_reachable():
    import pathlib
    src = ' '.join(p.read_text(encoding='utf8') for p in pathlib.Path(scan.HERE, 'vendor').rglob('*.py')) + pathlib.Path(scan.__file__).read_text(encoding='utf8')
    for word in ('py_clob_client', 'private_key', 'create_order', 'post_order', 'KalshiTrader'):
        assert word not in src


def test_basket_is_booked_with_all_legs_and_then_capped(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    ms = [mk(1, 'spreads', ['X', 'Y'], -6.5), mk(2, 'spreads', ['X', 'Y'], -2.5)]
    fee = {'feesEnabled': True, 'feeSchedule': {'rate': 0.05, 'exponent': 1, 'takerOnly': True}}
    for m in ms:
        m.update(fee)
    sched = scan.PolymarketSchedule.from_gamma_market(fee)

    async def quote(venue, mid):
        return scan.Quote(mid, venue, yes_ask=0.60 if mid == '1' else 0.45, no_ask=0.42 if mid == '1' else 0.57, schedule=sched)

    async def orderbook(venue, mid, depth):
        return {'yes': {'asks': [(0.60 if mid == '1' else 0.45, 9000)]}, 'no': {'asks': [(0.42 if mid == '1' else 0.57, 9000)]}}
    monkeypatch.setattr(scan.venues, 'quote', quote)
    monkeypatch.setattr(scan.venues, 'orderbook', orderbook)
    monkeypatch.setattr(scan, 'LEDGER', tmp_path / 'ledger.json')
    monkeypatch.setattr(scan, 'TRADES', tmp_path / 'trades.json')
    rel, trades, now = scan.relations(ms)[0], [], datetime(2026, 12, 25, tzinfo=timezone.utc)
    assert scan.simulate(rel, 100, trades, now) == 'Yes'
    saved = scan.load_trades()[0]
    assert [x['side'] for x in saved['legs']] == ['no', 'yes']
    assert saved['net_edge'] == pytest.approx(13 - 5 * (.42 * .58 + .45 * .55), abs=1e-4)
    assert scan.PaperLedger(scan.LEDGER).portfolio()['cash'] == pytest.approx(10_000 - 87 - saved['fees'], abs=1e-4)
    assert 'over $500' in scan.simulate(rel, 1000, trades, now)


def test_draw_and_one_known_team_are_exclusive():
    ms = [mk(1, 'moneyline', ['Yes', 'No'], title='X', q='Will X win on d?'),
          mk(2, 'moneyline', ['Yes', 'No'], title='Draw (X vs. Y)', q='Will X vs. Y end in a draw?')]
    assert rels(ms) == {('exclusivity', ('1', '2'))}
