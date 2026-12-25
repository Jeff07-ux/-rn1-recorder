"""How many milliseconds after an airport report does the price move?   python -m weather_ms.react [folder]
Times are true unix milliseconds: Polymarket's own stamps for prices, NOAA's Last-Modified (whole seconds) for publication, corrected PC time for 'we had it'."""
import collections, gzip, json, sys, time
from bisect import bisect_right
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import httpx
import numpy as np
from weather_ms import settle as s
from weather_ms.fast import ROOT, true_ms
from weather_ms.stations import US
CITY = {v[0]: k for k, v in US.items()}

def dead(B, before, now): return [k for k, (_, top) in B.items() if top is not None and top < now and (before is None or top >= before)]
def quote(Q, t): i = bisect_right([q[0] for q in Q], t); return tuple(Q[i - 1][1:3]) if i else None
def gone(Q, t, level):
    """Milliseconds after t until the best bid is at most level; None = not seen."""
    b = quote(Q, t)
    if b is not None and (b[0] or 0) <= level: return 0
    return next((q[0] - t for q in Q if q[0] > t and (q[1] or 0) <= level), None)
def mid(q): return None if q is None else ((q[0] or 0) + (1 if q[1] is None else q[1])) / 2
def moved(Q, t, wait, size):
    m = mid(quote(Q, t)); return None if m is None else next((q[0] - t for q in Q if t < q[0] <= t + wait and abs(mid(q[1:3]) - m) >= size - 1e-9), None)
def routine(raw): return not raw.startswith('SPECI')

def observed(head, pub_ms):
    """Observation time in unix seconds of a report head like 'KORD 251751': the latest such day and time before publication."""
    p = datetime.fromtimestamp(pub_ms / 1000, timezone.utc)
    for back in range(40):
        d = p - timedelta(days=back)
        if d.day == int(head[5:7]): t = d.replace(hour=int(head[7:9]), minute=int(head[9:11]), second=0, microsecond=0).timestamp(); return t if t * 1000 <= pub_ms else None

def load(root):
    """All rows with t in true unix milliseconds, each run corrected by its own clock checks. A slow answer gives a wrong clock, so only quick ones count."""
    G, L, info = collections.defaultdict(list), [], {}
    for f in sorted(Path(root).glob('*/*_wxms_*.jsonl.gz')): G[f.name.split('_wxms_')[1][:-9]] += [json.loads(l) for l in gzip.open(f, 'rt', encoding='utf8')]
    for run, rows in G.items():
        K = sorted((t, *r) for k, t, r in rows if k == 'clock'); C = [(t, o) for t, o, trip in K if trip < 1.5 * min(x[2] for x in K) + 20]
        info[run] = dict(checks=len(C), error_ms=[C[0][1], C[-1][1]] if C else None, round_trip_ms=min((x[2] for x in K), default=None)); L += [[k, true_ms(t, C) if C else t * 1000, r] for k, t, r in rows]
    return sorted(L, key=lambda x: x[1]), info

def fetch(url, params):
    for i in range(6):
        try:
            r = httpx.get(url, params=params, timeout=40)
            if r.status_code == 200: return r.json()
        except httpx.HTTPError: pass
        time.sleep(2 + 3 * i)
    raise RuntimeError(f'no answer from {url}')

def history(hours):
    from weather_ms.fast import ICAO
    R = collections.defaultdict(list)
    for i in ICAO:
        for x in fetch('https://aviationweather.gov/api/data/metar', dict(ids=i, format='json', hours=min(int(hours), 300))):
            if x['metarType'] == 'METAR': R[i].append((x['obsTime'], x['rawOb']))
    return {k: sorted(v) for k, v in R.items()}

def main(root=ROOT):
    L, info = load(root); print('runs and clock error', json.dumps(info)); print('errors', collections.Counter(tuple(r[:3]) for k, _, r in L if k == 'error').most_common(8)); tok, Q, lag, trades = {}, collections.defaultdict(list), [], set()
    for k, t, r in L:
        if k == 'tokens': tok.update(r)
        elif k == 'px' and r[0] == 'q': Q[r[2]].append((r[1], *r[3:])); lag.append(t - r[1])
        elif k == 'px': trades.add(tuple(r))
    for q in Q.values(): q.sort(key=lambda x: x[0])
    begin, end = min(t for k, t, _ in L if k == 'tokens'), L[-1][1]; print(f'hours {(end - begin) / 3.6e6:.2f}, quote changes {len(lag)}, trades {len(trades)}, price delay to us in ms (median, 90%, 99%)', np.percentile(lag, [50, 90, 99]).round().tolist() if lag else None); ev = {}
    for k, t, r in L:
        if k not in ('noaa', 'awc', 'iowa') or not r[0]: continue
        x = ev.setdefault(r[0], {}); x.setdefault(k, t); x.setdefault('raw', r[3].split('\n')[-1])
        if k == 'noaa': x.setdefault('pub', datetime.strptime(r[1], '%a, %d %b %Y %H:%M:%S GMT').replace(tzinfo=timezone.utc).timestamp() * 1000)
        if k == 'awc': x.setdefault('logged', datetime.fromisoformat(r[1].replace('Z', '+00:00')).timestamp() * 1000); x.setdefault('routine', routine(r[3]))
    ev, R, out, curve = {k: x for k, x in ev.items() if x.get('pub', 0) > begin}, history((end - begin) / 3.6e6 + 36), [], collections.defaultdict(list)
    for k, x in sorted(ev.items(), key=lambda z: z[1]['pub']):
        icao, pub = k[:4], x['pub']; city = CITY[icao]; zone = US[city][1]; obs = observed(k, pub)
        if obs is None: continue
        day = datetime.fromtimestamp(obs, ZoneInfo(zone)).strftime('%Y-%m-%d'); B = {a: s.bracket(v[2]) for a, v in tok.items() if v[:2] == [city, day]}; now = s.tenths(x['raw']); now = None if now is None else s.fahrenheit(now); old = s.high([z for z in R.get(icao, []) if z[0] < obs], zone, day)[0]; old = None if old is None else s.fahrenheit(old)
        mv = lambda t: min((m for m in (moved(Q[a], t, 1800_000, .03) for a in B) if m is not None), default=None); d = dead(B, old, now) if x.get('routine') and now is not None else []; ago = lambda n: round(x[n] - pub) if n in x else None
        out.append(dict(report=k, routine=x.get('routine'), f=now, before=old, noaa_ms=ago('noaa'), iowa_ms=ago('iowa'), official_logged_ms=ago('logged'), official_seen_ms=ago('awc'), move_ms=mv(pub), move_placebo_ms=mv(pub - 1200_000) if pub - 1200_000 > begin else None))
        for a in d:
            t = x['noaa']; i = bisect_right([q[0] for q in Q[a]], t); q = Q[a][i - 1] if i else None; b = lambda z: (quote(Q[a], z) or (None,))[0]
            out[-1].setdefault('dead', []).append(dict(bracket=tok[a][2][-40:], bid_60s_before=b(pub - 60_000), bid_at_publish=b(pub), bid_when_seen=q and q[1], shares_at_that_bid=q and q[3], bid_gone_after_ms=gone(Q[a], t, .01), sold_after_seen=round(sum(z[4] * z[3] for z in trades if z[2] == a and z[1] >= t and z[5] == 'SELL'), 2)))
        for o in (-300, -120, -60, -30, -10, 0, 1, 2, 5, 10, 30, 60, 120, 300, 600, 1200):
            if pub + o * 1000 < end: v = [abs(mid(quote(Q[a], pub + o * 1000)) - mid(quote(Q[a], pub - 300_000))) for a in B if quote(Q[a], pub - 300_000)]; v and curve[o].append(sum(v))
    for o in out: print(json.dumps(o))
    med = lambda k: (lambda v: dict(count=len(v), quarters=[round(float(z)) for z in np.percentile(v, [0, 25, 50, 75, 100])]) if v else None)([o[k] for o in out if o.get(k) is not None])
    for k, n in (('noaa_ms', 'NOAA file seen by us, ms after its publication'), ('iowa_ms', 'Iowa seen by us'), ('official_logged_ms', 'official site logged it'), ('official_seen_ms', 'official site seen by us'), ('move_ms', 'first price move of 3 cents'), ('move_placebo_ms', 'the same counted from 20 minutes BEFORE (chance)')): print(f'{n}:', med(k))
    D = [z for o in out for z in o.get('dead', [])]; print('dead brackets', len(D), 'still with a bid above 1 cent when we saw the report', sum((z['bid_when_seen'] or 0) > .01 for z in D)); print('dollars bid for them at that moment', round(sum((z['bid_when_seen'] or 0) * (z['shares_at_that_bid'] or 0) for z in D), 2))
    print('mean total price movement since 5 minutes before, by seconds after publication', {o: round(float(np.mean(v)), 3) for o, v in curve.items()}, 'reports', len(out))

if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf8'); main(*sys.argv[1:])
