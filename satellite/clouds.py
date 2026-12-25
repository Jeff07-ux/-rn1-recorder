"""Cloud around 11 US airports from GOES-East and, for the west coast, GOES-West pictures (public NOAA files), seen at 15, 18 and 21 UTC.   python -m satellite.clouds YEAR OUT.csv.gz [FIRST LAST]
Only pictures that were public two minutes before each time are used. Read-only: no orders, no accounts, no keys."""
import collections, csv, gzip, io, math, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import h5py, httpx, numpy as np

HOURS = (15, 18, 21); FIRST, LAST = '2020-10-01', '2026-12-24'; LAG = 120; HALF = 75
CITIES = {'Atlanta': (33.62972, -84.44223), 'Austin': (30.1831, -97.68063), 'Chicago': (41.96017, -87.93161), 'Dallas': (32.83836, -96.83584), 'Denver': (39.84657, -104.65623), 'Houston': (29.64582, -95.28214),
          'Los Angeles': (33.93817, -118.3866), 'Miami': (25.78806, -80.31692), 'NYC': (40.77945, -73.88027), 'San Francisco': (37.61961, -122.36561), 'Seattle': (47.44467, -122.31442)}
WEST = {'Los Angeles', 'San Francisco', 'Seattle'}      # the eastern satellite sees them too flat: no cloud thickness for San Francisco and Seattle
SIDES = ['n', 'ne', 'e', 'se', 's', 'sw', 'w', 'nw']; ZONES = ['r10', 'r30', 'r100'] + [s + str(k) for k in (1, 2) for s in SIDES]      # 1: 20 to 60 km, 2: 60 to 120 km
COLS = ['city', 'day', 'hour', 'age', 'age_before', 'age_thick'] + [p + z for p in ('now_', 'before_', 'thick_') for z in ZONES]
A, B, H, EAST = 6378137.0, 6356752.31414, 35786023.0 + 6378137.0, -75.0; E2 = 1 - (B / A) ** 2


def angles(lat, lon, over=EAST):
    """Scan angles (east, north) of a place, formula of the GOES-R product guide."""
    la, dl = math.atan((B / A) ** 2 * math.tan(math.radians(lat))), math.radians(lon - over); r = B / math.sqrt(1 - E2 * math.cos(la) ** 2)
    x, y, z = H - r * math.cos(la) * math.cos(dl), -r * math.cos(la) * math.sin(dl), r * math.sin(la); return math.asin(-y / math.sqrt(x * x + y * y + z * z)), math.atan(z / x)


def ground(x, y, over=EAST):
    """Latitude and longitude of scan angles; not a number outside the Earth."""
    a = np.sin(x) ** 2 + np.cos(x) ** 2 * (np.cos(y) ** 2 + (A / B) ** 2 * np.sin(y) ** 2); b = -2 * H * np.cos(x) * np.cos(y); c = H * H - A * A
    with np.errstate(invalid='ignore'): r = (-b - np.sqrt(b * b - 4 * a * c)) / (2 * a)
    u, v, w = r * np.cos(x) * np.cos(y), -r * np.sin(x), r * np.cos(x) * np.sin(y); return np.degrees(np.arctan((A / B) ** 2 * w / np.sqrt((H - u) ** 2 + v * v))), over - np.degrees(np.arctan(v / (H - u)))


def xy(n, scale, offset): return np.arange(n) * scale + offset


def zones(lat, lon, x, y, over=EAST):
    ax, ay = angles(lat, lon, over); i, j = int(abs(y - ay).argmin()), int(abs(x - ax).argmin()); R, C = slice(max(0, i - HALF), i + HALF + 1), slice(max(0, j - HALF), j + HALF + 1)
    row, col = (k.ravel() for k in np.meshgrid(np.arange(len(y))[R], np.arange(len(x))[C], indexing='ij')); la, lo = ground(x[col], y[row], over)
    n, e = (la - lat) * 111.2, (lo - lon) * 111.2 * math.cos(math.radians(lat)); d = np.hypot(n, e); s = np.round(np.degrees(np.arctan2(e, n)) % 360 / 45) % 8
    I = {f'r{k}': d <= k for k in (10, 30, 100)} | {z + str(k): (s == q) & (d > lo_) & (d <= hi) for k, lo_, hi in ((1, 20, 60), (2, 60, 120)) for q, z in enumerate(SIDES)}
    return dict(rows=R, cols=C, row=row, col=col) | {'in': I}


def stamp(k): return datetime.strptime(k[:13], '%Y%j%H%M%S').replace(tzinfo=timezone.utc).timestamp()
def times(name): m = re.search(r'_e(\d{13})\d*_c(\d{13})', name); return stamp(m[1]), stamp(m[2])


def pick(names, t):
    """(newest picture public before t, a picture at least half an hour older)"""
    P = sorted((times(k)[0], k) for k in names if times(k)[1] <= t - LAG and times(k)[0] <= t - LAG)
    if not P: return None, None
    old = [k for e, k in P if e <= P[-1][0] - 1800]; return P[-1][1], old[0] if old else None


def buckets(day, side):
    if side == 'west': return ['noaa-goes17'] if day < '2023-01-01' else ['noaa-goes18'] if day > '2023-01-14' else ['noaa-goes18', 'noaa-goes17']
    return ['noaa-goes16'] if day < '2025-04-01' else ['noaa-goes19'] if day > '2025-04-14' else ['noaa-goes19', 'noaa-goes16']


def numbers(d, R, C):
    """Old files store unsigned numbers as signed ones: read both the same way."""
    v = d[R, C]; bits = f'u{v.dtype.itemsize}'; fill = np.ravel(d.attrs['_FillValue'])[0].astype(bits); v = v.astype(bits); return np.where(v == fill, np.nan, v * float(np.ravel(d.attrs['scale_factor'])[0]) + float(np.ravel(d.attrs['add_offset'])[0]))


def share(mask, I):
    """Cloudy part of every zone; at least 30% of its pixels must be known."""
    ok = (mask == 0) | (mask == 1); return {z: round(float((mask[k & ok] == 1).mean()), 3) if (k & ok).sum() >= max(1, .3 * k.sum()) else math.nan for z, k in I.items()}


def thick(cod, mask, I):
    """Mean optical thickness, clear pixels count as zero; at least half of the cloudy pixels must have a value."""
    v = np.where(mask == 0, 0., cod); ok = ~np.isnan(v); full = lambda k: (k & ok).sum() >= max(1, .3 * k.sum()) and (k & ok & (mask == 1)).sum() >= .5 * (k & (mask == 1)).sum()
    return {z: round(float(v[k & ok].mean()), 2) if full(k) else math.nan for z, k in I.items()}


web = httpx.Client(timeout=60, headers={'User-Agent': 'temperature-research'}, limits=httpx.Limits(max_connections=24)); LOST = collections.Counter(); BYTES = [0]


def ask(url, **q):
    for n in range(5):
        try:
            r = web.get(url, params=q or None); r.raise_for_status(); BYTES[0] += len(r.content); return r
        except httpx.HTTPError:
            if n == 4: raise
            time.sleep(2 ** n)


def listing(product, day, hour, side):
    d = datetime.fromisoformat(day) + timedelta(hours=hour - 1)
    for b in buckets(day, side):
        K = re.findall(r'<Key>([^<]+\.nc)</Key>', ask(f'https://{b}.s3.amazonaws.com/', **{'list-type': '2', 'prefix': f'ABI-L2-{product}/{d:%Y/%j/%H}/'}).text)
        if K: return b, K
    return None, []


SEEN = {}
def layout(h):
    """Zones of every city for the grid of this file; the grid is the same in all files, so it is computed once."""
    g = lambda k: (len(h[k]), float(np.ravel(h[k].attrs['scale_factor'])[0]), float(np.ravel(h[k].attrs['add_offset'])[0])); over = float(np.ravel(h['goes_imager_projection'].attrs['longitude_of_projection_origin'])[0]); key = (over,) + tuple(round(v, 9) for k in 'xy' for v in g(k))
    if key not in SEEN: x, y = xy(*g('x')), xy(*g('y')); SEEN[key] = {n: zones(*p, x, y, over) for n, p in CITIES.items() if (n in WEST) == (over < -100)}
    return SEEN[key]


def picture(bucket, key, what):
    """{city: pixels around it}"""
    if not key: return None
    try:
        with h5py.File(io.BytesIO(ask(f'https://{bucket}.s3.amazonaws.com/{key}').content)) as h:
            Z = layout(h); return {n: (z['in'], (h['BCM'][z['rows'], z['cols']] if what == 'BCM' else numbers(h['COD'], z['rows'], z['cols'])).ravel()) for n, z in Z.items()}
    except (OSError, KeyError, httpx.HTTPError) as e: LOST[type(e).__name__] += 1; return None


def moment(day, hour, side):
    t = datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp() + hour * 3600; none = dict.fromkeys(ZONES, math.nan); age = lambda k: round((t - times(k)[0]) / 60, 1) if k else math.nan
    b, K = listing('ACMC', day, hour, side); q, T = listing('CODC', day, hour, side); new, old = pick(K, t); top, _ = pick(T, t); N, O, D = picture(b, new, 'BCM'), picture(b, old, 'BCM'), picture(q, top, 'COD'); out = []
    for n in CITIES:
        if (n in WEST) != (side == 'west'): continue
        S = share(N[n][1], N[n][0]) if N else none; P = share(O[n][1], O[n][0]) if O else none; C = thick(D[n][1], N[n][1], N[n][0]) if N and D else none
        out.append(dict(city=n, day=day, hour=hour, age=age(new) if N else math.nan, age_before=age(old) if O else math.nan, age_thick=age(top) if D else math.nan) | {'now_' + z: S[z] for z in ZONES} | {'before_' + z: P[z] for z in ZONES} | {'thick_' + z: C[z] for z in ZONES})
    return out


def main(year, path, first=FIRST, last=LAST):
    a, b = max(first, f'{year}-01-01'), min(last, f'{year}-12-31'); d0, n = datetime.fromisoformat(a), (datetime.fromisoformat(b) - datetime.fromisoformat(a)).days + 1; J = [((d0 + timedelta(days=i)).strftime('%Y-%m-%d'), h, side) for i in range(n) for h in HOURS for side in ('east', 'west')]; t0 = time.time(); R = []
    with ThreadPoolExecutor(8) as pool:
        for k, r in enumerate(pool.map(lambda j: moment(*j), J), 1):
            R += r
            if k % 100 == 0 or k == len(J): print(k, 'of', len(J), 'pictures times', round(time.time() - t0), 's', round(BYTES[0] / 1e9, 2), 'GB', flush=True)
    with gzip.open(path, 'wt', newline='') as f: w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(R)
    gone = lambda c: round(sum(r[c] != r[c] for r in R) / len(R), 3); print('rows', len(R), 'missing', {c: gone(c) for c in ('now_r30', 'before_r30', 'thick_r30')}, 'lost files', dict(LOST), 'oldest picture (minutes)', max((r['age'] for r in R if r['age'] == r['age']), default=None))
    if gone('now_r30') > .1: sys.exit('more than a tenth of the pictures is missing')


if __name__ == '__main__': main(*sys.argv[1:])
