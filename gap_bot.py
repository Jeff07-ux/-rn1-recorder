"""Gap bot: three $500 paper accounts on prices that contradict each other, over all large Polymarket events (2026-12-22, approved by the user).
Paper only: it reads the public price stream, sends no orders and uses no secrets.

Sets that must pay a known amount, whatever happens:
  exclusive  events where at most one answer can win (negRisk): No on k answers pays at least k-1. The exchange turns such a set into cash at once.
  date       same question, two deadlines: Yes(later) + No(earlier) pays at least 1. Held until both are settled.
  number     same question, two levels ("above 50", "above 60"): Yes(easier) + No(harder) pays at least 1. Held until both are settled.
A gap is a set that costs less than it pays, after fees. Every gap is logged with its duration. The accounts differ only in reaction time (LAGS).
Time is the exchange's own time stamp: messages wait HOLD seconds and are then played in order, so every account meets the book as it was LAG after the
gap appeared. Each leg is its own order at the price that was seen. If only some legs fill, the missing ones are tried once more LAG later (the set may then
cost at most what it pays), otherwise the filled legs are sold at the bid. Size: what is shown at the best price. The same offer counts once per REST seconds.
Not modelled: other bots taking the offer because of us, the exchange's extra delay for some markets, failed conversions.
Usage: python gap_bot.py --hours 5.5 [--out DIR] [--markets 6000]"""
import argparse, asyncio, heapq, itertools, json, math, os, re, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from rn1bot.http import GAMMA_API, Http
from rn1bot.recorder import PING_S, WS_URL, _loads, plan_shards

NAME, BANK, LAGS = "paper_gap", 500.0, {"ms50": .05, "ms300": .3, "ms800": .8}
MIN_GAIN, MIN_YEAR = .005, .15        # gain per $ of the set; and per year for sets that are held
MAX_SET, MIN_SHARES, MIN_USD = 200.0, 5.0, 1.0      # $ per purchase; smallest order
REST, CONVERT, HOLD = 30.0, 300.0, 2.0
REFRESH_S, SAVE_S, LOG_CAP, MAX_NEAR = 300.0, 600.0, 60, 1.15
MONTHS = "january february march april may june july august september october november december".split()
SKIP_TAGS = {"sports", "esports", "games"}
NEGATIVE = re.compile(r"\b(no|not|never|remain|remains|stay|stays|still|fail|fails|without|only|exactly|between|from|through|until|first|last|next)\b|n't")
UP = re.compile(r"\b(above|over|more than|at least|greater|reach|exceed|or more|or higher)\b|\(high\)|\d\+")
DOWN = re.compile(r"\b(below|under|less than|fewer|dip|at most|or less|or lower|or fewer)\b|\(low\)")
DATE = re.compile(r"\b(by|before)\s+(the end of\s+|end of\s+)?(" + "|".join(MONTHS) + r")(?:\s+(\d{1,2})(?:st|nd|rd|th)?)?(?:,?\s*(20\d\d))?\b")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?\s?(?:k|m|b|t|bn|million|billion|trillion)?\b", re.I)
BEFORE = re.compile(r"(above|over|more than|at least|greater than|reach|exceed|below|under|less than|fewer than|at most|dip to|hit|\(high\)|\(low\))\s*\$?$")
AFTER = re.compile(r"^\s?%?\s?(\+|or (more|higher|less|lower|fewer))")
TRADES = "time account kind what name legs sets price profit".split()
GAPS = "time kind name legs seconds best_gain_c usd_at_start".split()
HOURS = "hour kind gaps median_ms p90_ms over_50ms over_300ms over_800ms usd_shown gain_shown".split()


def fee(p: float, rate: float) -> float:
    return rate * p * (1 - p)


def number(s: str) -> float:
    x = re.match(r"[\d,]+(?:\.\d+)?", s)[0].replace(",", "")
    unit = s[len(re.match(r"[\d,]+(?:\.\d+)?", s)[0]):].strip().lower()
    return float(x) * {"k": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "bn": 1e9, "billion": 1e9, "t": 1e12, "trillion": 1e12}.get(unit, 1.0)


def date_key(q: str, year: int) -> tuple | None:
    """(question without its deadline, deadline) or None. "before March" ends one day earlier than "by March 1"."""
    q = q.lower()
    d = DATE.search(q)
    if not d or NEGATIVE.search(q[:d.start()] + q[d.end():]):
        return None
    mo, day = MONTHS.index(d[3]) + 1, int(d[4]) if d[4] else (1 if d[1] == "before" and not d[2] else 31)
    return q[:d.start()] + "#" + q[d.end():], (int(d[5]) if d[5] else year, mo, day - (d[1] == "before"))


def number_pairs(ms: list) -> list:
    """(easier, harder) markets: the same question and end, only the number of the level differs, and the wording says which one is harder."""
    g, out = {}, []
    for m in ms:
        q = m["q"].lower()
        if NEGATIVE.search(q) or bool(UP.search(q)) == bool(DOWN.search(q)):
            continue
        v = [(number(x[0]), bool(BEFORE.search(q[:x.start()]) or AFTER.search(q[x.end():]))) for x in NUM.finditer(q)]
        if v:
            g.setdefault((NUM.sub("#", q), m["end"]), []).append((v, bool(UP.search(q)), m))
    for x in g.values():
        for (v, up, a), (w, _, b) in itertools.combinations(x, 2):
            k = [i for i in range(len(v)) if v[i][0] != w[i][0]]
            if len(k) == 1 and v[k[0]][1]:
                low, high = (a, b) if v[k[0]][0] < w[k[0]][0] else (b, a)
                out.append((low, high) if up else (high, low))
    return out


def groups_of(events: list, now: float) -> tuple[dict, list]:
    """Markets {Yes token: market} and sets [dict(kind, name, legs [(token, yes)], pay, end)] of the open events, with the price the list shows (cost / pay)."""
    M, G = {}, []
    for e in events:
        if SKIP_TAGS & {str(t.get("label")).lower() for t in e.get("tags") or []}:
            continue
        ms = []
        for m in e.get("markets") or []:
            try:
                tok, end = json.loads(m["clobTokenIds"]), datetime.fromisoformat(m["endDate"].replace("Z", "+00:00")).timestamp()
                if m.get("closed") or not m.get("acceptingOrders") or json.loads(m["outcomes"]) != ["Yes", "No"]:
                    continue
            except (KeyError, TypeError, ValueError):
                continue
            f = (m.get("feeSchedule") or {}) if m.get("feesEnabled", True) else {}
            if f and (f.get("exponent") or 1) != 1:
                continue
            ms.append(dict(tok=tok[0], cid=m["conditionId"].lower(), q=m["question"], end=end, rate=float(f.get("rate") or 0), bid=float(m.get("bestBid") or 0),
                           ask=float(m.get("bestAsk") or 1), neg=bool(m.get("negRisk"))))
        S = []
        if e.get("negRisk") and len(ms) > 1 and all(m["neg"] for m in ms):
            S.append(("exclusive", e["title"], [(m, False) for m in ms]))
        by = {}
        for m in ms:
            k = date_key(m["q"], datetime.fromtimestamp(m["end"], timezone.utc).year)
            if k:
                by.setdefault(k[0], []).append((k[1], m))
        for x in by.values():
            for (d1, a), (d2, b) in itertools.combinations(sorted(x, key=lambda z: z[0]), 2):
                if d1 < d2 and a["end"] <= b["end"]:
                    S.append(("date", b["q"], [(b, True), (a, False)]))
        S += [("number", a["q"], [(a, True), (b, False)]) for a, b in number_pairs(ms)]
        for kind, name, legs in S:
            P = [(m["ask"], m) if yes else (1 - m["bid"], m) for m, yes in legs if yes or kind != "exclusive" or m["bid"] > 0]
            if len(P) < 2:
                continue
            pay = len(P) - 1 if kind == "exclusive" else 1
            G.append(dict(kind=kind, name=name, legs=[(m["tok"], y) for m, y in legs], end=max(m["end"] for m, _ in legs), near=sum(p + fee(p, m["rate"]) for p, m in P) / pay))
            M |= {m["tok"]: m for m, _ in legs}
    return M, G


def choose(G: list, most: int) -> list:
    """The sets closest to a gap: date pairs may fill a quarter of the `most` markets, exclusive events up to three quarters, number pairs the rest."""
    out, seen = [], set()
    for kind, room in (("date", most // 4), ("exclusive", 3 * most // 4), ("number", most)):
        for g in sorted((g for g in G if g["kind"] == kind and g["near"] <= MAX_NEAR), key=lambda g: g["near"]):
            t = {x for x, _ in g["legs"]}
            if len(seen | t) <= room:
                seen |= t
                out.append(g)
    return out


class Engine:
    """Books, gaps and accounts, driven by time-stamped changes."""

    def __init__(self, state: dict | None = None):
        self.M, self.G, self.of, self.books = {}, {}, {}, {}
        self.acc = state or {n: {"cash": BANK, "held": [], "closed": 0.0, "n": {}} for n in LAGS}
        self.open, self.used, self.busy, self.todo, self.seq = {}, {}, set(), [], itertools.count()
        self.gaps, self.trades, self.now = [], [], 0.0

    # ---- books
    def watch(self, M: dict, G: list) -> None:
        self.M |= M
        self.G = {(g["kind"], *g["legs"]): g for g in G}
        self.of = {}
        for k, g in self.G.items():
            for t, _ in g["legs"]:
                self.of.setdefault(t, []).append(k)
        for k in [k for k in self.open if k not in self.G]:
            self.shut(self.now, k)

    def shut(self, ts: float, k: tuple) -> None:
        """The gap ends, or we stop watching it: log it."""
        o = self.open.pop(k, None)
        if o:
            self.gaps.append([o[0], k[0], o[4], o[3], ts - o[0], o[1], o[2]])

    def lost(self, tokens) -> None:
        """A connection broke: these books are unknown until the next full book."""
        for t in tokens:
            self.books.pop(t, None)
            for k in self.of.get(t, ()):
                self.open.pop(k, None)

    def full(self, ts: float, t: str, bids: list, asks: list) -> None:
        self.step(ts)
        b, a = dict(bids), dict(asks)
        self.books[t] = [b, a, max(b, default=0.0), min(a, default=1.0)]
        self.check(ts, t)

    def change(self, ts: float, t: str, side: int, price: float, size: float, bb: float, ba: float) -> None:
        self.step(ts)
        x = self.books.get(t)
        if x is None:
            return
        if size > 0:
            x[side][price] = size
        else:
            x[side].pop(price, None)
        if (bb, ba) != (x[2], x[3]):
            x[2], x[3] = bb, ba
            self.check(ts, t)
        elif price in (bb, ba) and any(k in self.open for k in self.of.get(t, ())):
            self.check(ts, t)                                 # another size at the best price of an open gap

    def ask(self, t: str, yes: bool) -> tuple:
        """(price, shares shown) to buy Yes or No now; price 1 when there is no offer."""
        x = self.books.get(t)
        if x is None or x[2] >= x[3]:
            return 1.0, 0.0
        return (x[3], x[1].get(x[3], 0.0)) if yes else (round(1 - x[2], 6), x[0].get(x[2], 0.0))

    def bid(self, t: str, yes: bool) -> float:
        x = self.books.get(t)
        return 0.0 if x is None else x[2] if yes else 1 - x[3]

    def quote(self, g: dict) -> tuple | None:
        """(pay, cost with fees, legs [(token, yes, price, shares)]) of the cheapest version of a set."""
        L = []
        for t, yes in g["legs"]:
            p, q = self.ask(t, yes)
            if p >= 1:                                        # no offer, or an unknown book
                if g["kind"] != "exclusive":
                    return None
                continue                                      # this answer stays out: at most one of the others can still win
            L.append((t, yes, p, q))
        if len(L) < 2:
            return None
        return len(L) - 1 if g["kind"] == "exclusive" else 1, sum(p + fee(p, self.M[t]["rate"]) for t, _, p, _ in L), L

    # ---- gaps
    def check(self, ts: float, t: str) -> None:
        for k in self.of.get(t, ()):
            g, z = self.G[k], self.quote(self.G[k])
            gain = z[0] - z[1] if z else 0.0
            if gain <= 1e-9:
                self.shut(ts, k)
                continue
            o = self.open.get(k)
            if o is None:
                self.open[k] = [ts, gain, min(q for *_, q in z[2]) * z[1], len(z[2]), g["name"]]
            else:
                o[1] = max(o[1], gain)
            r = gain / z[1]
            if r >= MIN_GAIN and (g["kind"] == "exclusive" or r * 365 / max((g["end"] - ts) / 86400, 1) >= MIN_YEAR):
                for n in LAGS:
                    self.order(ts, n, k, g, z)

    # ---- accounts
    def later(self, ts: float, f, *a) -> None:
        heapq.heappush(self.todo, (ts, next(self.seq), f, a))

    def step(self, ts: float) -> None:
        """Everything that is due before ts."""
        self.now = max(self.now, ts)
        while self.todo and self.todo[0][0] <= ts:
            t, _, f, a = heapq.heappop(self.todo)
            f(t, *a)

    def note(self, ts, n, g, what, legs, sets, price, profit) -> None:
        self.trades.append([ts, n, g["kind"], what, g["name"], legs, sets, price, profit])
        c = self.acc[n]["n"]
        c[what] = c.get(what, 0) + 1

    def order(self, ts: float, n: str, k: tuple, g: dict, z: tuple) -> None:
        a, (pay, cost, L) = self.acc[n], z
        if (n, k) in self.busy or any(self.used.get((n, t, y, p), 0) > ts for t, y, p, _ in L):
            return
        x = math.floor(min(min(q for *_, q in L), min(a["cash"], MAX_SET) / cost) + 1e-9)
        if x < MIN_SHARES or x * min(p for _, _, p, _ in L) < MIN_USD:
            return
        for t, y, p, _ in L:
            self.used[n, t, y, p] = ts + REST
        self.busy.add((n, k))
        a["cash"] -= x * cost                                 # reserved until the orders are done
        self.later(ts + LAGS[n], self.arrive, n, k, g, pay, x, x * cost, L)

    def arrive(self, ts: float, n: str, k: tuple, g: dict, pay: int, x: float, kept: float, L: list) -> None:
        got = []
        for t, y, lim, _ in L:
            p, q = self.ask(t, y)
            got.append((t, y, p, min(x, math.floor(q))) if p <= lim + 1e-9 and q >= 1 else (t, y, lim, 0))
        spent = sum(q * (p + fee(p, self.M[t]["rate"])) for t, _, p, q in got)
        lo, hi = min(q for *_, q in got), max(q for *_, q in got)
        if not hi:
            self.acc[n]["cash"] += kept
            self.busy.discard((n, k))
            return self.note(ts, n, g, "missed", len(L), x, 0.0, 0.0)
        if lo == hi:
            return self.done(ts, n, k, g, pay, lo, kept, spent, L, "bought")
        self.later(ts + LAGS[n], self.repair, n, k, g, pay, kept, spent, got, hi)

    def repair(self, ts: float, n: str, k: tuple, g: dict, pay: int, kept: float, spent: float, got: list, hi: float) -> None:
        """Some legs are missing: complete the sets when that still costs at most what they pay, sell the rest."""
        c = lambda t, p: p + fee(p, self.M[t]["rate"])
        levels, now = sorted({q for *_, q in got if q} | {hi}, reverse=True), {}
        for t, y, p, q in got:                                # shares we already took are gone
            z = self.ask(t, y)
            now[t] = (z[0], z[1] - q if abs(z[0] - p) < 1e-9 else z[1])
        full, extra = min(q for *_, q in got), 0.0
        for lv in levels:                                     # as many full sets as possible
            miss = [(t, lv - q) for t, _, _, q in got if q < lv]
            if any(now[t][0] >= 1 or now[t][1] < q for t, q in miss):
                continue
            add = sum(q * c(t, now[t][0]) for t, q in miss)
            if spent * 1.0 + add <= pay * lv + sum(max(q - lv, 0) * c(t, p) for t, _, p, q in got) + 1e-9:
                full, extra = lv, add
                break
        spent += extra
        lost = 0.0
        for t, y, p, q in got:
            if q > full:
                b = max(self.bid(t, y), 0.0)
                back = (q - full) * (b - fee(b, self.M[t]["rate"]))
                lost += (q - full) * c(t, p) - back
                spent -= (q - full) * c(t, p)
        self.acc[n]["cash"] -= lost
        self.acc[n]["closed"] -= lost
        if lost:
            self.note(ts, n, g, "undone", len(got), hi - full, 0.0, -lost)
        self.done(ts, n, k, g, pay, full, kept, spent, got, "repaired")

    def done(self, ts, n, k, g, pay, sets, kept, spent, L, what) -> None:
        a = self.acc[n]
        a["cash"] += kept - spent
        self.busy.discard((n, k))
        if not sets:
            return
        self.note(ts, n, g, what, len(L), sets, spent / sets, 0.0)
        a["held"].append(dict(kind=g["kind"], name=g["name"], sets=sets, cost=spent, pay=pay, legs=[(self.M[z[0]]["cid"], z[1]) for z in L], due=ts + CONVERT if g["kind"] == "exclusive" else None))

    def settle(self, ts: float, res: dict) -> None:
        """Exclusive sets become cash after CONVERT seconds; the others get what their markets really paid. res: {cid: price of Yes at the end}."""
        for n, a in self.acc.items():
            for h in list(a["held"]):
                if h["due"] is not None:
                    if h["due"] > ts:
                        continue
                    got = h["sets"] * h["pay"]
                elif all(c in res for c, _ in h["legs"]):
                    got = h["sets"] * sum(res[c] if y else 1 - res[c] for c, y in h["legs"])
                else:
                    continue
                a["held"].remove(h)
                a["cash"] += got
                a["closed"] += got - h["cost"]
                self.note(ts, n, h, "paid", len(h["legs"]), h["sets"], got / h["sets"], got - h["cost"])


# -------------------------------------------------------------------- files
def append(f: Path, head: list, rows: list) -> None:
    import csv
    new = not f.exists()
    with f.open("a", encoding="utf-8", newline="") as o:
        w = csv.writer(o, lineterminator="\n")
        if new:
            w.writerow(head)
        w.writerows([[round(v, 5) if isinstance(v, float) else v for v in r] for r in rows])


def utc(t: float) -> str:
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]


def save(d: Path, e: Engine, meta: dict) -> None:
    d.mkdir(parents=True, exist_ok=True)
    tr, e.trades, gp, e.gaps = e.trades, [], e.gaps, []
    append(d / "trades.csv", TRADES, [[utc(r[0]), *r[1:]] for r in tr])
    best = sorted(gp, key=lambda r: -r[4] * r[6])[:LOG_CAP]
    append(d / "gaps.csv", GAPS, [[utc(r[0]), *r[1:5], 100 * r[5], r[6]] for r in sorted(best)])
    H, now = [], datetime.fromtimestamp(meta["t"], timezone.utc).strftime("%Y%m%d%H%M")
    for k in ("exclusive", "date", "number"):
        x = [r for r in gp if r[1] == k]
        s = np.array([r[4] for r in x])
        if len(x):
            H.append([now, k, len(x), 1e3 * float(np.median(s)), 1e3 * float(np.quantile(s, .9)), *(int((s > v).sum()) for v in LAGS.values()), sum(r[6] for r in x), sum(r[6] * r[5] for r in x)])
    append(d / "hours.csv", HOURS, H)
    meta["watched_h"] = round(meta.get("watched_h", 0) + (meta["t"] - meta.get("last", meta["t"])) / 3600, 4)
    meta["last"] = meta["t"]
    tmp = d / "state.tmp"
    acc = {n: a | {"cash": a["cash"] + sum(z[3][5] for z in e.todo if z[2] == e.arrive and z[3][0] == n) + sum(z[3][4] - z[3][5] for z in e.todo if z[2] == e.repair and z[3][0] == n)} for n, a in e.acc.items()}
    tmp.write_text(json.dumps({"acc": acc, "meta": meta}))
    os.replace(tmp, d / "state.json")
    report(d, e, meta)


def report(d: Path, e: Engine, meta: dict) -> None:
    L = [f"# Gap bot, three paper accounts of ${BANK:g}", "", f"No real orders. Last update {utc(meta['t'])[:16]} UTC, {meta['watched_h']:.1f} hours watched, {meta.get('markets', 0)} markets in {meta.get('sets', 0)} sets now. "
         "Rules fixed on 2026-12-22 (gap_bot.py). The accounts differ only in reaction time.", "",
         "| Reaction time | Sets bought | Completed late | Undone | Missed | Closed profit $ | Held at cost $ | Worth when held sets pay $ |", "|---|---|---|---|---|---|---|---|"]
    for n, a in e.acc.items():
        c, held = a["n"], sum(h["cost"] for h in a["held"])
        L.append(f"| {1000 * LAGS[n]:.0f} ms | {c.get('bought', 0)} | {c.get('repaired', 0)} | {c.get('undone', 0)} | {c.get('missed', 0)} | {a['closed']:+.2f} | {held:.0f} | {BANK + a['closed'] + sum(h['sets'] * h['pay'] - h['cost'] for h in a['held']):.2f} |")
    f = d / "hours.csv"
    if f.exists():
        import csv
        T = Counter()
        for r in csv.DictReader(f.open(encoding="utf-8")):
            for c in ("gaps", "over_50ms", "over_300ms", "over_800ms", "gain_shown"):
                T[r["kind"], c] += float(r[c])
        L += ["", "| Kind of gap | Seen | Longer than 50 ms | 300 ms | 800 ms | Profit shown at the start $ |", "|---|---|---|---|---|---|"]
        L += [f"| {k} | {T[k, 'gaps']:.0f} | {T[k, 'over_50ms']:.0f} | {T[k, 'over_300ms']:.0f} | {T[k, 'over_800ms']:.0f} | {T[k, 'gain_shown']:.2f} |" for k in ("exclusive", "date", "number") if T[k, "gaps"]]
    (d / "SCORECARD.md").write_text("\n".join(L) + "\n", encoding="utf-8")


# -------------------------------------------------------------------- live
def fetch_events(http: Http) -> list:
    def page(o):
        try:
            return http.get(GAMMA_API + "/events", {"closed": "false", "active": "true", "limit": 100, "offset": o, "order": "volume24hr", "ascending": "false"}, limiter="gamma", retries=3) or []
        except Exception:  # noqa: BLE001 - one missing page is no reason to stop
            return []
    with ThreadPoolExecutor(5) as ex:
        return list({e["id"]: e for p in ex.map(page, range(0, 2001, 100)) for e in p}.values())


def fetch_results(http: Http, cids: list) -> dict:
    out = {}
    for i in range(0, len(cids), 40):
        for m in http.get(GAMMA_API + "/markets", {"condition_ids": cids[i:i + 40], "closed": "true", "limit": 100}, limiter="gamma", retries=3) or []:
            p = json.loads(m.get("outcomePrices") or "[]")
            if m.get("closed") and len(p) == 2 and m.get("umaResolutionStatus", "resolved") == "resolved":
                out[m["conditionId"].lower()] = float(p[0])
    return out


class Live:
    def __init__(self, out: Path, hours: float, most: int):
        self.d, self.stop_at, self.most, self.http = out / NAME, time.time() + hours * 3600, most, Http()
        f = self.d / "state.json"
        s = json.loads(f.read_text()) if f.exists() else {}
        self.e, self.meta = Engine(s.get("acc")), s.get("meta", {}) | {"t": time.time(), "last": time.time()}
        self.heap, self.seq, self.shards, self.tasks, self.stat = [], itertools.count(), [], [], Counter()

    def put(self, x: dict) -> None:
        ty, ts = x.get("event_type"), int(x.get("timestamp") or 0) / 1000
        if ty == "price_change":
            for c in x.get("price_changes") or []:
                if c.get("asset_id") in self.e.M:
                    heapq.heappush(self.heap, (ts, next(self.seq), "c", (c["asset_id"], 0 if c.get("side") == "BUY" else 1, float(c["price"]), float(c["size"]), float(c.get("best_bid") or 0), float(c.get("best_ask") or 1))))
        elif ty == "book" and x.get("asset_id") in self.e.M:
            v = [[(float(z["price"]), float(z["size"])) for z in x.get(k) or []] for k in ("bids", "asks")]
            heapq.heappush(self.heap, (ts if x.get("live") is None else x["live"], next(self.seq), "b", (x["asset_id"], *v)))

    async def shard(self, toks: list) -> None:
        import websockets
        wait = 1.0
        while True:
            try:
                async with websockets.connect(WS_URL, ping_interval=None, max_size=None, open_timeout=20, max_queue=64) as ws:
                    await ws.send(json.dumps({"assets_ids": toks, "type": "market"}))
                    ping, first = time.monotonic(), set()
                    while True:
                        try:
                            msg = await asyncio.wait_for(ws.recv(), timeout=PING_S)
                        except asyncio.TimeoutError:
                            msg = None
                        if time.monotonic() - ping >= PING_S:
                            await ws.send("PING")
                            ping = time.monotonic()
                        if msg is None or msg == "PONG":
                            continue
                        rt, data = time.time(), _loads(msg)
                        for x in data if isinstance(data, list) else [data]:
                            self.stat["msgs"] += 1
                            if x.get("event_type") == "book" and x.get("asset_id") not in first:
                                first.add(x.get("asset_id"))
                                x["live"] = rt - 1            # the first book of a quiet market carries an old time; changes that follow it are newer than this
                            elif x.get("timestamp"):
                                self.stat["lag"] += rt - int(x["timestamp"]) / 1000
                                self.stat["lagged"] += 1
                            self.put(x)
                        wait = 1.0
            except asyncio.CancelledError:
                raise
            except Exception as err:  # noqa: BLE001 - reconnect on any failure
                self.stat["reconnects"] += 1
                print(utc(time.time()), "socket", type(err).__name__, str(err)[:120], flush=True)
            heapq.heappush(self.heap, (time.time(), next(self.seq), "l", (toks,)))
            await asyncio.sleep(wait)
            wait = min(2 * wait, 30)

    async def refresh(self) -> None:
        while True:
            try:
                ev = await asyncio.to_thread(fetch_events, self.http)
                M, G = groups_of(ev, time.time())
                G = choose(G, self.most)
                if G:
                    want = {t for g in G for t, _ in g["legs"]}
                    self.e.watch({t: M[t] for t in want}, G)
                    close, new = plan_shards(self.shards, want)
                    for i in sorted(close, reverse=True):
                        self.tasks.pop(i).cancel()
                        self.e.lost(self.shards.pop(i))
                    for s in new:
                        self.shards.append(s)
                        self.tasks.append(asyncio.create_task(self.shard(sorted(s))))
                    self.meta |= {"markets": len(want), "sets": len(G)}
                    print(utc(time.time()), len(ev), "events,", dict(Counter(g["kind"] for g in G)), len(want), "markets,", len(self.shards), "sockets", flush=True)
                cids = sorted({c for a in self.e.acc.values() for h in a["held"] if h["due"] is None for c, _ in h["legs"]})
                res = await asyncio.to_thread(fetch_results, self.http, cids) if cids else {}
                self.e.settle(time.time() - HOLD, res)
            except Exception as err:  # noqa: BLE001
                print(utc(time.time()), "refresh", type(err).__name__, str(err)[:200], flush=True)
            await asyncio.sleep(REFRESH_S)

    def play(self, upto: float) -> None:
        e = self.e
        while self.heap and self.heap[0][0] <= upto:
            ts, _, k, a = heapq.heappop(self.heap)
            if ts < e.now - .001 and k != "l":
                self.stat["late"] += 1
                ts = e.now
            if k == "c":
                e.change(ts, *a)
            elif k == "b":
                e.full(ts, *a)
            else:
                e.lost(*a)
        e.step(upto)

    async def run(self) -> None:
        r, saved = asyncio.create_task(self.refresh()), time.time()
        while time.time() < self.stop_at:
            await asyncio.sleep(.1)
            self.play(time.time() - HOLD)
            if time.time() - saved >= SAVE_S:
                saved = time.time()
                self.write()
        r.cancel()
        for t in self.tasks:
            t.cancel()
        end = time.time()
        self.play(end)
        self.e.step(math.inf)                                 # orders under way
        for k in list(self.e.open):
            self.e.shut(end, k)
        self.write()

    def write(self) -> None:
        self.meta["t"], s = time.time(), self.stat
        print(utc(time.time()), dict(msgs=s["msgs"], lag_s=round(s["lag"] / max(s["lagged"], 1), 3), late=s["late"], reconnects=s["reconnects"], gaps=len(self.e.gaps), books=len(self.e.books)),
              {n: (round(a["cash"], 2), round(a["closed"], 2), a["n"]) for n, a in self.e.acc.items()}, flush=True)
        self.stat = Counter()
        self.e.used = {k: v for k, v in self.e.used.items() if v > self.e.now}
        save(self.d, self.e, self.meta)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=5.5)
    ap.add_argument("--out", type=Path, default=Path(__file__).parent)
    ap.add_argument("--markets", type=int, default=6000)
    a = ap.parse_args()
    asyncio.run(Live(a.out.resolve(), a.hours, a.markets).run())
