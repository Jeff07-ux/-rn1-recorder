"""Paper-only constraint scan of Polymarket sports markets with Oracle3's engine.

  python scan.py run [--sweeps N] [--every SECONDS]   find, check, simulate, report
  python scan.py settle                               book results of finished games
  python scan.py watch --until EPOCH --out DIR        scan without a break, keep totals in DIR

Only public market data is read. Orders go to a local JSON ledger; the vendored
Oracle3 files contain no code that can send an order.
"""
import argparse
import asyncio
import collections
import itertools
import json
import os
import re
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'vendor'))
from oracle3.arbitrage import Quote, check_constraint  # noqa: E402
from oracle3.fees import PolymarketSchedule  # noqa: E402
from oracle3.mcp_server import venues  # noqa: E402
from oracle3.mcp_server.paper import PaperLedger  # noqa: E402

GAMMA, CLOB = venues.GAMMA_API, venues.CLOB_API
TYPES = ('moneyline', 'spreads', 'totals')
MIN_LIQUIDITY = MIN_VOLUME = DEPTH_THRESHOLD = 1000.0
DEPTH_BAND = 0.05        # effective depth = ask dollars within 5 cents of best ask, both sides
BASKET_USD = 100.0       # fixed practice size
MAX_BASKET, MARKET_CAP, DAY_CAP, DATE_CAP, DEPTH_SHARE = 500.0, 0.05, 0.20, 0.30, 0.20
NOTHING = 'No qualifying sports-market constraint opportunities today.'


# -- relations --------------------------------------------------------------

@dataclass
class Relation:
    kind: str
    markets: list


def game_key(m):
    e = m['events'][0]
    return e.get('gameId') or re.sub(r'-more-markets$', '', e['slug'])


def claim(m):
    """What the market's first outcome says about the final score, or None."""
    outs, typ = json.loads(m['outcomes']), m['sportsMarketType']
    if typ == 'spreads' and m.get('line') is not None:
        return ('win', outs[0], -float(m['line']))
    if typ == 'totals' and m.get('line') is not None and outs[0] == 'Over':
        return ('over', re.sub(r'O/U [\d.]+', 'O/U #', m['question'].split(':')[-1]).strip(), float(m['line']))
    if typ == 'moneyline':
        if outs[0] != 'Yes':
            return ('win', outs[0], 0.0)
        if 'end in a draw' in m['question']:
            return ('draw', '', 0.0)
        if m.get('groupItemTitle'):
            return ('win', m['groupItemTitle'], 0.0)
    return None


def team_names(markets):
    names = set()
    for m in markets:
        c, outs = claim(m), json.loads(m['outcomes'])
        if c and c[0] == 'win':
            names |= {c[1]} if outs[0] == 'Yes' else set(outs)
    return names


def pair(a, b, two_teams):
    """Relation kinds between claims a and b, as (kind, a_first)."""
    if a[0] == b[0] and a[1] == b[1] and a[0] in ('win', 'over'):
        return [('implication', x) for x in ((True, False) if a[2] == b[2] else (a[2] > b[2],))]
    kinds = {a[0], b[0]}
    if kinds == {'win', 'draw'} or (two_teams and kinds == {'win'}):
        return [('exclusivity', True)]
    if kinds == {'win', 'over'}:
        win, over = (a, b) if a[0] == 'win' else (b, a)
        # Winning by more than t means more than t points were scored in total.
        if over[1] == 'O/U #' and win[2] >= over[2]:
            return [('implication', win is a)]
    return []


def relations(markets):
    games = collections.defaultdict(list)
    for m in markets:
        if claim(m):
            games[game_key(m)].append(m)
    out = []
    for ms in games.values():
        two = len(team_names(ms)) == 2
        for a, b in itertools.combinations(ms, 2):
            for kind, first in pair(claim(a), claim(b), two):
                out.append(Relation(kind, [a, b] if first else [b, a]))
        three = [m for m in ms if m['sportsMarketType'] == 'moneyline' and json.loads(m['outcomes'])[0] == 'Yes']
        if two and len(three) == 3 and sorted(claim(m)[0] for m in three) == ['draw', 'win', 'win']:
            out.append(Relation('event_sum', three))
    return out


# -- prices, size, results ----------------------------------------------------

def effective_depth(book):
    return sum(p * q for side in ('yes', 'no') for p, q in book[side] if p <= book[side][0][0] + DEPTH_BAND + 1e-9)


def quotes_for(rel, books):
    return [Quote(m['id'], 'polymarket', schedule=PolymarketSchedule.from_gamma_market(m), title=m['question'],
                  yes_ask=books[m['id']]['yes'][0][0] if books[m['id']]['yes'] else None,
                  no_ask=books[m['id']]['no'][0][0] if books[m['id']]['no'] else None) for m in rel.markets]


def evaluate(rel, books, contracts):
    """Oracle3's cheapest basket at the best executable asks, fees included."""
    return check_constraint(rel.kind, quotes_for(rel, books), contracts=contracts).best


def cap_problem(nav, legs, day_used, date_used, market_used):
    """legs: (market id, dollars with fee, contracts, contracts offered at the leg price)."""
    total = sum(leg[1] for leg in legs)
    if total > MAX_BASKET:
        return f'basket ${total:.0f} over ${MAX_BASKET:.0f}'
    for mid, usd, qty, offered in legs:
        if usd + market_used.get(mid, 0) > MARKET_CAP * nav:
            return f'market {mid} over 5% of NAV'
        if qty > DEPTH_SHARE * offered:
            return f'market {mid}: size over 20% of depth ({qty:.0f} of {offered:.0f} contracts)'
    if day_used + total > DAY_CAP * nav:
        return 'daily cap of 20% of NAV'
    if date_used + total > DATE_CAP * nav:
        return 'settlement date cap of 30% of NAV'
    return None


def payout(m):
    """(first outcome, second outcome) dollars per share once finally resolved."""
    if not m.get('closed') or m.get('umaResolutionStatus') != 'resolved':
        return None
    p = tuple(float(x) for x in json.loads(m['outcomePrices']))
    return p if p in ((0, 1), (1, 0), (0.5, 0.5)) else None


def realized(trade, payouts):
    if any(leg['market_id'] not in payouts for leg in trade['legs']):
        return None
    return sum(leg['contracts'] * payouts[leg['market_id']][leg['side'] == 'no'] - leg['cost'] - leg['fee'] for leg in trade['legs'])


# -- network --------------------------------------------------------------------

def fetch_markets(c):
    out = {}
    for off in range(0, 20_000, 100):
        r = c.get(f'{GAMMA}/markets', params=[('sports_market_types', t) for t in TYPES] + [
            ('closed', 'false'), ('active', 'true'), ('liquidity_num_min', MIN_LIQUIDITY), ('volume_num_min', MIN_VOLUME),
            ('order', 'id'), ('ascending', 'true'), ('limit', 100), ('offset', off)])
        r.raise_for_status()
        page = r.json()
        out.update({m['id']: m for m in page})
        if len(page) < 100:
            break
    # Check the server's filtering instead of trusting it.
    return [m for m in out.values() if m.get('acceptingOrders') and m.get('sportsMarketType') in TYPES
            and float(m.get('liquidityNum') or 0) >= MIN_LIQUIDITY and float(m.get('volumeNum') or 0) >= MIN_VOLUME]


def fetch_books(c, markets):
    token = {t: (m['id'], side) for m in markets for t, side in zip(json.loads(m['clobTokenIds']), ('yes', 'no'))}
    books = {m['id']: {'yes': [], 'no': []} for m in markets}
    ids = list(token)
    for i in range(0, len(ids), 200):
        r = c.post(f'{CLOB}/books', json=[{'token_id': t} for t in ids[i:i + 200]])
        r.raise_for_status()
        for b in r.json():
            mid, side = token[b['asset_id']]
            books[mid][side] = sorted((float(x['price']), float(x['size'])) for x in b['asks'])
    return books


# -- one run --------------------------------------------------------------------

LEDGER, TRADES = HERE / 'state' / 'ledger.json', HERE / 'state' / 'trades.json'


def load_trades():
    return json.loads(TRADES.read_text(encoding='utf8')) if TRADES.exists() else []


def save_trades(trades):
    TRADES.parent.mkdir(exist_ok=True)
    tmp = TRADES.with_suffix('.tmp')
    tmp.write_text(json.dumps(trades, indent=1), encoding='utf8')
    os.replace(tmp, TRADES)


def rel_key(rel, basket):
    return f'{rel.kind}|' + ','.join(f'{leg.market_id}:{leg.side}' for leg in basket.legs)


def label(leg, markets):
    m = next(m for m in markets if m['id'] == leg.market_id)
    outs, side = json.loads(m['outcomes']), leg.side == 'no'
    return f"{outs[side]} [{m['question']}] @ {leg.price:g}"


async def confirm(rel, contracts):
    """Re-read each leg through Oracle3's own market-data code just before ordering."""
    quotes = await asyncio.gather(*(venues.quote('polymarket', m['id']) for m in rel.markets))
    books = await asyncio.gather(*(venues.orderbook('polymarket', m['id'], 50) for m in rel.markets))
    basket = check_constraint(rel.kind, list(quotes), contracts=contracts).best
    return basket, {m['id']: b for m, b in zip(rel.markets, books)}, {q.market_id: q.schedule for q in quotes}


def simulate(rel, contracts, trades, now):
    basket, books, schedules = asyncio.run(confirm(rel, contracts))
    if basket is None or basket.net_edge <= 0:
        return 'edge gone on re-check'
    start = (rel.markets[0].get('gameStartTime') or rel.markets[0].get('endDate') or '')
    day, date = now.date().isoformat(), start[:10]
    open_ = [t for t in trades if t.get('pnl') is None]
    nav = 10_000 + sum(t['pnl'] for t in trades if t.get('pnl') is not None)
    used = collections.Counter()
    for t in open_:
        for leg in t['legs']:
            used[leg['market_id']] += leg['cost'] + leg['fee']
    size = lambda t: sum(x['cost'] + x['fee'] for x in t['legs'])  # noqa: E731
    legs = [(x.market_id, x.cost + x.fee, x.contracts,
             sum(q for p, q in books[x.market_id][x.side]['asks'] if p <= x.price + 1e-9)) for x in basket.legs]
    problem = cap_problem(nav, legs, sum(size(t) for t in trades if t['time'][:10] == day),
                          sum(size(t) for t in open_ if t['settlement_date'] == date), used)
    if problem:
        return problem
    ledger, key, done = PaperLedger(LEDGER), rel_key(rel, basket), []
    for x in basket.legs:
        fill = ledger.buy(venue='polymarket', market_id=x.market_id, side=x.side, contracts=x.contracts, limit_price=x.price,
                          asks=books[x.market_id][x.side]['asks'], schedule=schedules[x.market_id], request_id=f'{key}|{now.isoformat()}|{x.market_id}')
        if fill['status'] != 'filled':
            raise RuntimeError(f'paper leg not filled after depth check: {fill}')
        done.append({'market_id': x.market_id, 'side': x.side, 'contracts': x.contracts, 'price': x.price, 'cost': fill['cost'],
                     'fee': fill['fees'], 'what': label(x, rel.markets)})
    begin = datetime.fromisoformat(start.replace('Z', '+00:00')) if start else None
    trades.append({'key': key, 'time': now.isoformat(timespec='seconds'), 'relation': rel.kind, 'game': rel.markets[0]['events'][0]['title'],
                   'legs': done, 'gross_edge': basket.gross_edge, 'fees': basket.fees, 'net_edge': basket.net_edge,
                   'settlement_date': date, 'expected_settlement': (begin + timedelta(hours=4)).isoformat() if begin else None, 'pnl': None})
    save_trades(trades)
    return 'Yes'


def scan_batch(c, sweeps, every, trades, stop=float('inf'), found=None):
    """One market list, several order book sweeps. Every basket with a gross edge is kept in 'found' (the caller's dict survives an error)."""
    found, best, tally = {} if found is None else found, {}, collections.Counter()
    markets = fetch_markets(c)
    n = 0
    while n < sweeps and (n == 0 or time.time() + every < stop):
        if n:
            time.sleep(every)
        n += 1
        t0 = time.time()
        books = fetch_books(c, markets)
        deep = [m for m in markets if effective_depth(books[m['id']]) >= DEPTH_THRESHOLD]
        rels = relations(deep)
        for rel in rels:
            unit = evaluate(rel, books, 1)
            if unit is None:
                tally['relation without executable asks'] += 1
                continue
            contracts = float(int(BASKET_USD / unit.cost))
            b = evaluate(rel, books, contracts)
            tally[rel.kind] += 1
            k = rel_key(rel, b)
            if rel.kind not in best or b.net_edge / b.cost > best[rel.kind][1].net_edge / best[rel.kind][1].cost:
                best[rel.kind] = (rel, b)
            if b.gross_edge <= 0:
                continue
            if k not in found:
                found[k] = [rel, b, 'No (eaten by fees)', 0]
            found[k][3] += 1
            if b.net_edge > found[k][1].net_edge:
                found[k][1] = b
            if b.net_edge > 0 and found[k][2] != 'Yes':
                held = any(t['key'] == k and t['pnl'] is None for t in trades)
                why = 'already held' if held else simulate(rel, contracts, trades, datetime.now(timezone.utc))
                found[k][2] = why if why == 'Yes' else f'No ({why})'
        print(f'sweep {n}: {len(deep)} deep markets, {len(rels)} relations, books read and checked in {time.time() - t0:.1f}s', flush=True)
    return dict(markets=markets, deep=deep, rels=rels, found=found, best=best, tally=tally, sweeps=n)


def run(sweeps, every):
    now = datetime.now(timezone.utc)
    trades = load_trades()
    with httpx.Client(timeout=30) as c:
        r = scan_batch(c, sweeps, every, trades)
    types = collections.Counter(m['sportsMarketType'] for m in r['markets'])
    text = report(now, r['markets'], types, r['deep'], r['rels'], r['found'], r['best'], r['tally'], trades, sweeps)
    path = HERE / 'reports' / f'{now:%Y-%m-%d_%H%M%S}.md'
    path.parent.mkdir(exist_ok=True)
    path.write_text(text, encoding='utf8')
    print(text, f'\nsaved {path}')


# -- long watch -------------------------------------------------------------------

def add_line(path, row):
    with open(path, 'a', encoding='utf8') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')


def read_lines(path):
    return [json.loads(x) for x in path.read_text(encoding='utf8').splitlines()] if path.exists() else []


def watch(stop, out, every=10, sweeps=30):
    """Scan until stop (epoch seconds). Markets are listed again for each batch. The saved files are continued after a restart."""
    global LEDGER, TRADES
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    TRADES = out / 'trades.json'
    while time.time() < stop:
        now = datetime.fromtimestamp(time.time(), timezone.utc)
        # Oracle3's ledger never pays out, so one ledger for all days would run out of cash. trades.json holds the results and the limits.
        LEDGER = out / f'ledger_{now:%Y-%m-%d}.json'
        row, found = dict(time=now.isoformat(timespec='seconds'), error=None), {}
        try:
            trades = load_trades()
            if any(t['pnl'] is None for t in trades):
                settle()
                trades = load_trades()
            with httpx.Client(timeout=30) as c:
                r = scan_batch(c, sweeps, every, trades, stop, found)
            row |= dict(sweeps=r['sweeps'], markets=len(r['markets']), deep=len(r['deep']), relations=len(r['rels']), checks=sum(r['tally'].values()),
                        best={k: round(100 * b.net_edge / b.cost, 3) for k, (_, b) in r['best'].items()})
        except Exception as e:  # noqa: BLE001  (a bad answer from the exchange must not end a two-week watch)
            row['error'] = f'{type(e).__name__}: {e}'[:300]
            print('batch failed:', row['error'], flush=True)
        for k, (rel, b, placed, seen) in found.items():
            add_line(out / 'edges.jsonl', dict(time=row['time'], key=k, game=rel.markets[0]['events'][0]['title'], relation=rel.kind, cost=b.cost, gross=b.gross_edge, fees=b.fees,
                                               net=b.net_edge, seen=seen, placed=placed, legs=[label(x, rel.markets) for x in b.legs]))
        add_line(out / 'batches.jsonl', row)
        (out / 'SCORECARD.md').write_text(scorecard(read_lines(out / 'batches.jsonl'), read_lines(out / 'edges.jsonl'), load_trades()), encoding='utf8')
        time.sleep(30 if row['error'] else every)


def scorecard(batches, edges, trades):
    ok = [b for b in batches if not b['error']]
    net, done = [e for e in edges if e['net'] > 0], [t for t in trades if t['pnl'] is not None]
    out = ['# Oracle3 constraint scan, Polymarket sports, paper only', '', f"{batches[0]['time']} to {batches[-1]['time']} UTC. No real orders.", '',
           f"- Order book sweeps: {sum(b['sweeps'] for b in ok):,}; basket checks: {sum(b['checks'] for b in ok):,}",
           f"- Failed batches: {len(batches) - len(ok)} of {len(batches)}" + (f" (last: {[b['error'] for b in batches if b['error']][-1]})" if len(ok) < len(batches) else '')]
    if ok:
        out.append(f"- Last batch: {ok[-1]['markets']} markets, {ok[-1]['deep']} deep enough, {ok[-1]['relations']} relations")
    out += [f"- Different baskets with an edge before fees: {len({e['key'] for e in edges})}; after fees: {len({e['key'] for e in net})}",
            f"- Paper trades: {len(trades)}, settled: {len(done)}, expected ${sum(t['net_edge'] for t in done):.2f}, actual ${sum(t['pnl'] for t in done):.2f}", '']
    if not net:
        out.append(NOTHING.replace(' today', ' so far'))
    else:
        out += ['| Time | Game | Relation | Basket | Cost | Gross | Fees | Net | Sweeps seen | Paper order |', '|' + '---|' * 10]
        for e in sorted(net, key=lambda e: -e['net'])[:50]:
            legs = ' + '.join(e['legs']).replace('|', '/')
            out.append(f"| {e['time'][:16]} | {e['game']} | {e['relation']} | {legs} | ${e['cost']:.2f} | ${e['gross']:.2f} | ${e['fees']:.2f} | ${e['net']:.2f} | {e['seen']} | {e['placed']} |")
    out += ['', 'Closest basket so far, net per $100:']
    for kind in sorted({k for b in ok for k in b['best']}):
        out.append(f"- {kind}: ${max(b['best'][kind] for b in ok if kind in b['best']):.2f}")
    return '\n'.join(out) + '\n'


def report(now, markets, types, deep, rels, found, best, tally, trades, sweeps):
    rows = sorted(found.values(), key=lambda r: -r[1].net_edge)
    today = [t for t in trades if (t.get('settled_at') or '')[:10] == now.date().isoformat()]
    nav = 10_000 + sum(t['pnl'] for t in trades if t['pnl'] is not None)
    open_ = [t for t in trades if t['pnl'] is None]
    out = [f'## Oracle3 Paper Run — {now:%Y-%m-%d %H:%M} UTC', '', '### Scan Scope', '- Exchange: Polymarket',
           '- Category: Sports (MONEYLINE / SPREAD / TOTAL)',
           '- Filters: liquidity ≥ $1,000, depth ≥ $1,000, volume ≥ $1,000',
           f'- Passed liquidity and volume: {len(markets)} ({dict(types)}); passed depth too: {len(deep)}',
           f'- Relations checked: {len(rels)} per sweep, {sweeps} sweeps', '', '### Opportunities Found (sorted by net_edge)']
    if not any(r[1].net_edge > 0 for r in rows):
        out += [NOTHING, '']
    if rows:
        out += ['| Market ID | Relation | Executable Basket | Gross Edge | Fees | Net Edge | Paper Order Placed? |', '|---|---|---|---|---|---|---|']
        for rel, b, placed, seen in rows:
            fees = ' + '.join(f'{x.fee:.2f}' for x in b.legs)
            out.append(f"| {', '.join(x.market_id for x in b.legs)} | {rel.kind} | {' + '.join(label(x, rel.markets) for x in b.legs).replace('|', '/')}, "
                       f"{b.contracts:.0f} contracts (seen {seen}x) | ${b.gross_edge:.2f} | {fees} = ${b.fees:.2f} | ${b.net_edge:.2f} | {placed} |")
    out += ['', '### Simulated Positions', f'- Current paper portfolio net value: ${nav:,.2f} (open positions at cost)',
            f'- Open simulated positions: {len(open_)}']
    out += [f"  - {t['game']}: {t['relation']}, net_edge ${t['net_edge']:.2f}, settles about {t['expected_settlement']}" for t in open_]
    out += [f"- Realized paper P&L today: ${sum(t['pnl'] for t in today):.2f}", '', '### Key Observations',
            f"- Number of gross edges eaten by fees today: {sum(r[1].net_edge <= 0 for r in rows)}",
            f'- Number of markets skipped due to insufficient liquidity/depth: {len(markets) - len(deep)} on depth (liquidity and volume are filtered by Polymarket before download)',
            f'- Checks done: {dict(tally)}', '- Closest basket of each relation type, per $100:']
    for kind, (rel, b) in best.items():
        s = 100 / b.cost
        out.append(f"  - {kind}: gross ${b.gross_edge * s:.2f}, fees ${b.fees * s:.2f}, net ${b.net_edge * s:.2f}: {' + '.join(label(x, rel.markets) for x in b.legs)}")
    return '\n'.join(out)


def settle():
    trades = load_trades()
    with httpx.Client(timeout=30) as c:
        for t in trades:
            if t['pnl'] is not None:
                continue
            pay = {}
            for leg in t['legs']:
                r = c.get(f"{GAMMA}/markets/{leg['market_id']}")
                r.raise_for_status()
                p = payout(r.json())
                if p:
                    pay[leg['market_id']] = p
            t['pnl'] = realized(t, pay)
            if t['pnl'] is not None:
                t['settled_at'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
            print(t['game'], t['relation'], f"expected ${t['net_edge']:.2f}", 'actual', 'not settled yet' if t['pnl'] is None else f"${t['pnl']:.2f}")
    if trades:
        save_trades(trades)
    else:
        print('no simulated trades to settle')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=['run', 'settle', 'watch'])
    p.add_argument('--sweeps', type=int, default=5)
    p.add_argument('--every', type=float, default=8)
    p.add_argument('--until', type=float, help='watch: stop at this time, epoch seconds')
    p.add_argument('--out', help='watch: folder for the results')
    a = p.parse_args()
    if a.what == 'watch':
        watch(a.until, a.out)
    else:
        run(a.sweeps, a.every) if a.what == 'run' else settle()
