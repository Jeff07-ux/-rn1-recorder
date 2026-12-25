import json

import pytest

import scan
from test_scan import mk


@pytest.fixture
def world(monkeypatch, tmp_path):
    """Two linked spreads (X -6.5 implies X -2.5) with changeable asks and a fake clock."""
    ms = [mk(1, 'spreads', ['X', 'Y'], -6.5), mk(2, 'spreads', ['X', 'Y'], -2.5)]
    w = dict(asks={'1': (.60, .42), '2': (.45, .57)}, t=1_798_000_000.0, down=False, sims=0)
    def markets(c):
        if w['down']: raise scan.httpx.ConnectError('down')
        return ms
    monkeypatch.setattr(scan, 'fetch_markets', markets)
    monkeypatch.setattr(scan, 'fetch_books', lambda c, m: {k: {'yes': [(y, 9000)], 'no': [(n, 9000)]} for k, (y, n) in w['asks'].items()})
    monkeypatch.setattr(scan, 'simulate', lambda *a: w.__setitem__('sims', w['sims'] + 1) or 'edge gone on re-check')
    monkeypatch.setattr(scan.time, 'time', lambda: w['t']); monkeypatch.setattr(scan.time, 'sleep', lambda s: w.__setitem__('t', w['t'] + s))
    monkeypatch.setattr(scan, 'LEDGER', scan.LEDGER); monkeypatch.setattr(scan, 'TRADES', scan.TRADES)
    return w, tmp_path


def lines(p): return [json.loads(x) for x in p.read_text(encoding='utf8').splitlines()] if p.exists() else []


def test_stops_on_time_and_logs_each_batch(world):
    w, out = world; t0 = w['t']
    scan.watch(t0 + 600, out, every=10, sweeps=20)
    assert t0 + 590 <= w['t'] <= t0 + 620
    b = lines(out / 'batches.jsonl')
    assert sum(x['sweeps'] for x in b) == pytest.approx(60, abs=3) and all(x['relations'] == 1 for x in b)


def test_edge_is_logged_and_scorecard_counts_it(world):
    w, out = world
    scan.watch(w['t'] + 100, out, every=10, sweeps=5)
    e = lines(out / 'edges.jsonl')
    assert e and e[0]['net'] > 0 and e[0]['placed'].startswith('No') and w['sims'] > 0
    assert 'edge gone on re-check' in (out / 'SCORECARD.md').read_text(encoding='utf8')


def test_no_edge_is_said_plainly(world):
    w, out = world; w['asks'] = {'1': (.60, .47), '2': (.56, .57)}
    scan.watch(w['t'] + 100, out, every=10, sweeps=5)
    assert not lines(out / 'edges.jsonl') and 'No qualifying sports-market constraint opportunities so far' in (out / 'SCORECARD.md').read_text(encoding='utf8')


def test_network_failure_is_counted_and_does_not_stop_the_watch(world):
    w, out = world; w['down'] = True; t0 = w['t']
    scan.watch(t0 + 200, out, every=10, sweeps=5)
    assert w['t'] >= t0 + 190 and 'Failed batches' in (out / 'SCORECARD.md').read_text(encoding='utf8') and all(x['error'] for x in lines(out / 'batches.jsonl'))


def test_restart_continues_the_same_files(world):
    w, out = world
    scan.watch(w['t'] + 60, out, every=10, sweeps=5); n = len(lines(out / 'batches.jsonl'))
    scan.watch(w['t'] + 60, out, every=10, sweeps=5)
    assert len(lines(out / 'batches.jsonl')) > n


def test_each_day_has_its_own_ledger_so_cash_never_runs_out(world):
    w, out = world
    scan.watch(w['t'] + 30, out, every=10, sweeps=2); a = scan.LEDGER; w['t'] += 86400
    scan.watch(w['t'] + 30, out, every=10, sweeps=2)
    assert a != scan.LEDGER and a.parent == out and scan.TRADES == out / 'trades.json'


def test_edges_seen_before_a_failure_are_kept(world, monkeypatch):
    w, out = world; good, n = scan.fetch_books, [0]
    def books(c, m):
        n[0] += 1
        if n[0] == 3: raise scan.httpx.ReadTimeout('slow')
        return good(c, m)
    monkeypatch.setattr(scan, 'fetch_books', books)
    scan.watch(w['t'] + 25, out, every=10, sweeps=5)
    assert lines(out / 'batches.jsonl')[0]['error'] and lines(out / 'edges.jsonl')[0]['seen'] == 2
