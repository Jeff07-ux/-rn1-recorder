"""Millisecond recorder: when does an airport report become public, and when does the price move? Read only, no account.   python -m weather_ms.fast [--minutes N]
Sources: NOAA's file server, the official site aviationweather.gov, Iowa Mesonet, Polymarket's price stream.
Every row is [kind, t, data], t = clock of this computer in seconds. The error of that clock is measured every 2 minutes (rows 'clock': milliseconds to add, round trip)."""
import argparse, asyncio, gzip, json, os, re, socket, struct, threading, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import httpx, websockets
from weather_ms.stations import US
ROOT, WS = Path('data/recorder'), 'wss://ws-subscriptions-clob.polymarket.com/ws/market'
ICAO = [v[0] for v in US.values()]

def ntp(host):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(3); a = time.time(); s.sendto(b'\x1b' + 47 * b'\0', (host, 123)); d = s.recv(48); b = time.time()
    r, t = [x - 2208988800 + y / 2 ** 32 for x, y in (struct.unpack('!II', d[i:i + 8]) for i in (32, 40))]; return ((r - a) + (t - b)) / 2 * 1000, (b - a - (t - r)) * 1000
def best(samples): return min(samples, key=lambda x: x[1])[0]
def true_ms(t, clock):
    """PC seconds to true unix milliseconds. clock: (PC seconds, ms to add), sorted."""
    if t <= clock[0][0]: return t * 1000 + clock[0][1]
    for (a, x), (b, y) in zip(clock, clock[1:]):
        if t <= b: return t * 1000 + x + (y - x) * (t - a) / (b - a)
    return t * 1000 + clock[-1][1]
def head(raw): m = re.search(r'\b(K[A-Z]{3}) (\d{6})Z', raw); return f'{m[1]} {m[2]}' if m else None
def slim(e, ours):
    k, F = e.get('event_type'), lambda x: float(x) if x not in (None, '') else None
    if k == 'price_change': return [['c', int(e['timestamp']), c['asset_id'], F(c.get('best_bid')), F(c.get('best_ask')), F(c['price']), F(c['size']), c['side']] for c in e['price_changes'] if c['asset_id'] in ours]
    if e.get('asset_id') not in ours: return []
    if k == 'book': b, a = max(((F(x['price']), F(x['size'])) for x in e['bids']), default=(None, None)), min(((F(x['price']), F(x['size'])) for x in e['asks']), default=(None, None)); return [['b', int(e['timestamp']), e['asset_id'], b[0], a[0], b[1], a[1]]]
    if k == 'last_trade_price': return [['t', int(e['timestamp']), e['asset_id'], F(e['price']), F(e['size']), e['side']]]
    return []

def fresh(row, last):
    """Quotes only when the best bid or ask of the token changed; trades always."""
    if row[0] == 't': return True
    q = (row[3], row[4]); old = last.get(row[2]); last[row[2]] = q; return q != old

class Books:
    """Keeps the whole book of our tokens; gives a row only when a best price or its size changes: ['q', Polymarket ms, token, bid, ask, bid size, ask size]."""
    def __init__(self, ours): self.ours, self.book, self.last = ours, {}, {}
    def apply(self, e):
        if e.get('event_type') == 'book' and e.get('asset_id') in self.ours: ch = [e['asset_id']]; self.book[ch[0]] = {'BUY': {float(x['price']): float(x['size']) for x in e['bids']}, 'SELL': {float(x['price']): float(x['size']) for x in e['asks']}}
        elif e.get('event_type') == 'price_change':
            ch = []
            for c in e['price_changes']:
                b = self.book.get(c['asset_id'])
                if b is None: continue
                p, q = float(c['price']), float(c['size']); ch.append(c['asset_id'])
                if q: b[c['side']][p] = q
                else: b[c['side']].pop(p, None)
        else: return []
        out = []
        for a in dict.fromkeys(ch):
            b, s = self.book[a]['BUY'], self.book[a]['SELL']; x, y = max(b, default=None), min(s, default=None); row = [x, y, b.get(x), s.get(y)]
            if self.last.get(a) != row: self.last[a] = row; out.append(['q', int(e['timestamp']), a, *row])
        return out

class Fast:
    def __init__(self, root=ROOT, run=None): self.root, self.run_id, self.stop, self.rows = Path(root), run or os.environ.get('GITHUB_RUN_ID', 'local'), threading.Event(), []
    def put(self, kind, t, row): self.rows.append((kind, t, row))
    def flush(self):
        rows, self.rows = self.rows, []; out = {}
        for k, t, r in rows: out.setdefault(datetime.fromtimestamp(t, timezone.utc).strftime('%Y%m%d/%H'), []).append(json.dumps([k, round(t, 4), r], separators=(',', ':')))
        for n, v in out.items():
            p = self.root / f'{n}_wxms_{self.run_id}.jsonl.gz'; p.parent.mkdir(parents=True, exist_ok=True)
            with open(p, 'ab') as f: f.write(gzip.compress(('\n'.join(v) + '\n').encode()))
    def writer(self): self.stop.wait(5); self.flush()
    def guard(self, fn, *a):
        while not self.stop.is_set():
            try: fn(*a)
            except Exception as e: self.put('error', time.time(), [fn.__name__, *map(str, a), type(e).__name__, str(e)[:120]]); self.stop.wait(2)
    def clock(self):
        s = []
        for h in ('time.cloudflare.com', 'time.google.com') * 3:
            try: s.append(ntp(h))
            except OSError: pass
        if s: self.put('clock', time.time(), [round(best(s), 2), round(min(x[1] for x in s), 1)])
        self.stop.wait(120)
    def pause(self, fast, slow):                     # hourly reports appear between minute 50 and 5
        self.stop.wait(fast if (time.time() / 60) % 60 >= 50 or (time.time() / 60) % 60 < 5 else slow)
    def noaa(self, icao):
        c, last, u = httpx.Client(timeout=8, headers={'User-Agent': 'temperature-research'}), None, f'https://tgftp.nws.noaa.gov/data/observations/metar/stations/{icao}.TXT'
        while not self.stop.is_set():
            a = time.time(); r = c.get(u, headers={'If-Modified-Since': last} if last else {}); t = time.time()
            if r.status_code == 200 and r.headers.get('last-modified') != last: last = r.headers.get('last-modified'); self.put('noaa', t, [head(r.text), last, round((t - a) * 1000), r.text.strip()])
            elif r.status_code not in (200, 304): raise RuntimeError(f'status {r.status_code}')
            self.pause(2, 15)
    def awc(self):
        c, seen = httpx.Client(timeout=15, headers={'User-Agent': 'temperature-research'}), {}
        while not self.stop.is_set():
            a = time.time(); r = c.get('https://aviationweather.gov/api/data/metar', params=dict(ids=','.join(ICAO), format='json')); t = time.time()
            if r.status_code != 200: raise RuntimeError(f'status {r.status_code}')
            for x in r.json():
                if seen.get(x['icaoId']) != x['rawOb']: seen[x['icaoId']] = x['rawOb']; self.put('awc', t, [head(x['rawOb']), x['receiptTime'], round((t - a) * 1000), x['rawOb']])
            self.pause(4, 20)
    def iowa(self):
        c, seen = httpx.Client(timeout=15, headers={'User-Agent': 'temperature-research'}), {}
        while not self.stop.is_set():
            a = time.time(); r = c.get('https://mesonet.agron.iastate.edu/api/1/currents.json', params=dict(station=[v[2] for v in US.values()])); t = time.time()
            if r.status_code != 200: raise RuntimeError(f'status {r.status_code}')
            for x in r.json()['data']:
                raw = x.get('raw') or ''
                if head(raw) and seen.get(x['station']) != raw: seen[x['station']] = raw; self.put('iowa', t, [head(raw), None, round((t - a) * 1000), raw])
            self.pause(5, 30)
    def tokens(self):
        """Yes tokens of the events of the running local day of every station."""
        out, c, cur = {}, httpx.Client(timeout=25), None
        want = {k: datetime.now(ZoneInfo(v[1])) for k, v in US.items()}
        while True:
            r = c.get('https://gamma-api.polymarket.com/events/keyset', params=dict(tag_slug='daily-temperature', closed='false', limit=100, **({'after_cursor': cur} if cur else {}))); r.raise_for_status(); j = r.json()
            for e in j['events']:
                m = re.match(r'Highest temperature in (.+) on (\w+) (\d+)\?$', e['title'].replace('New York City', 'NYC'))
                if m and m[1] in US and (m[2], int(m[3])) == (want[m[1]].strftime('%B'), want[m[1]].day):
                    for x in e['markets']:
                        if not x.get('closed'): out[json.loads(x['clobTokenIds'])[0]] = [m[1], want[m[1]].strftime('%Y-%m-%d'), x['question']]
            cur = j.get('next_cursor')
            if not cur or not j['events']: return out
    def prices(self): asyncio.run(self._prices())
    async def _prices(self):
        T = await asyncio.to_thread(self.tokens); self.put('tokens', time.time(), T); ours, books, end = set(T), Books(set(T)), time.time() + 1800         # new list every 30 minutes
        async with websockets.connect(WS, max_size=2 ** 25, ping_interval=None) as w:
            await w.send(json.dumps(dict(type='market', assets_ids=sorted(T)))); ping = 0
            while time.time() < end and not self.stop.is_set():
                if time.time() - ping > 10: await w.send('PING'); ping = time.time()
                try: m = await asyncio.wait_for(w.recv(), 5)
                except asyncio.TimeoutError: continue
                t = time.time()
                if m == 'PONG': self.put('pong', t, 0); continue
                j = json.loads(m)
                for e in j if isinstance(j, list) else [j]:
                    for row in books.apply(e) + [x for x in slim(e, ours) if x[0] == 't']: self.put('px', t, row)
    def run(self, minutes):
        for fn, *a in [(self.writer,), (self.clock,), (self.awc,), (self.iowa,), (self.prices,)] + [(self.noaa, i) for i in ICAO]: threading.Thread(target=self.guard, args=(fn, *a), daemon=True).start()
        self.stop.wait(minutes * 60); self.stop.set(); time.sleep(1); self.flush()

if __name__ == '__main__': p = argparse.ArgumentParser(); p.add_argument('--minutes', type=float, default=330); Fast().run(p.parse_args().minutes)
