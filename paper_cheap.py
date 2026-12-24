"""Paper test of the cheap-level rule: four $1,000 accounts on Polymarket's "dip to / reach $X" markets (2026-12-24, approved by the user).
No real orders, no wallet, no key: it only reads public prices. Design: rustbot/docs/superpowers/specs/2026-12-24-cheap-level-paper-test-design.md.

Every 5 seconds: Binance prices. Every 10 seconds: all order books, a new fair price for every level (cheap_rule.py), then buys, sales, payouts.
Usage: python paper_cheap.py run --hours 5.4 --out paper_cheap        Results: python cheap_report.py paper_cheap"""
import argparse, bisect, csv, gzip, json, math, os, random, re, sys, time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import requests

import cheap_accounts as A
import cheap_book as B
import cheap_rule as R

COINS = {"bitcoin": "BTCUSDT", "ethereum": "ETHUSDT", "solana": "SOLUSDT", "xrp": "XRPUSDT"}
SLUG = re.compile(r"^what-price-will-(bitcoin|ethereum|solana|xrp)-hit-")
ts = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
LAST_BUY, END = ts("2027-04-01T00:00:00Z"), ts("2027-04-05T00:00:00Z")
PRICE_EVERY, BOOK_EVERY, MAX_PRICE_AGE, MAX_BOOK_AGE = 5, 10, 15, 30
HALF = 1800


def parse_market(m, slug):
    """The fields the bot needs, or None when it is not an open "dip to / reach" market of the four coins."""
    coin, q = SLUG.match(slug or ""), (m.get("question") or "").lower()
    ty = "dip" if " dip to " in q else "reach" if " reach " in q else None
    k = re.search(r"\$([\d,]*\.?\d+)([km]?)\b", q)
    if not (coin and ty and k and m.get("clobTokenIds") and m.get("endDate")) or m.get("closed"):
        return None
    f = m.get("feeSchedule") or {}
    return dict(cid=m["conditionId"], q=m["question"], coin=coin[1], ty=ty, K=float(k[1].replace(",", "")) * {"": 1, "k": 1e3, "m": 1e6}[k[2]],
                start=ts(m["startDate"]) if m.get("startDate") else 0, end=ts(m["endDate"]), tok=json.loads(m["clobTokenIds"])[0], ev=slug,
                volume=float(m.get("volume") or 0), rate=float(f.get("rate", 0)) if m.get("feesEnabled") else 0.0, exp=float(f.get("exponent", 1)),
                min_shares=float(m.get("orderMinSize") or 5))


class Web:
    """Public price sources. Every method raises on failure."""

    def __init__(self):
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": "paper-research/1.0", "Accept-Encoding": "gzip"})
        self.s.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=8))

    def _get(self, url, **params):
        r = self.s.get(url, params=params, timeout=10)
        r.raise_for_status()
        return r.json()

    def markets(self):
        out = {}
        for tag in COINS:
            for off in range(0, 1000, 100):
                E = self._get("https://gamma-api.polymarket.com/events", tag_slug=tag, closed="false", active="true", limit=100, offset=off)
                for e in E:
                    for m in e.get("markets", []):
                        x = parse_market(m, e["slug"])
                        if x:
                            out[x["cid"]] = x
                if len(E) < 100:
                    break
        return out

    def books(self, tokens):
        out = {}
        for i in range(0, len(tokens), 100):
            r = self.s.post("https://clob.polymarket.com/books", json=[{"token_id": t} for t in tokens[i:i + 100]], timeout=10)
            r.raise_for_status()
            out.update({b["asset_id"]: b for b in r.json()})
        return out

    def prices(self):
        r = self._get("https://data-api.binance.vision/api/v3/ticker/price", symbols=json.dumps(list(COINS.values()), separators=(",", ":")))
        p = {x["symbol"]: float(x["price"]) for x in r}
        return {c: p[s] for c, s in COINS.items()}

    def candles(self, coin, step, n):
        """[(open time, high, low, close)]"""
        return [(x[0] / 1000, float(x[2]), float(x[3]), float(x[4])) for x in
                self._get("https://data-api.binance.vision/api/v3/klines", symbol=COINS[coin], interval=step, limit=n)]

    def history(self, tok, start, end):
        d = self._get("https://data-api.polymarket.com/v2/prices-history", token_id=tok, start=int(start), end=int(end), bucketSeconds=HALF)["data"]
        return sorted((float(x["timestamp"]), float(x["price"])) for x in d)

    def result(self, cid):
        """What one Yes share paid, or None while it is not final."""
        m = self._get("https://gamma-api.polymarket.com/markets", condition_ids=cid, closed="true")
        return float(json.loads(m[0]["outcomePrices"])[0]) if m and m[0].get("closed") and m[0].get("outcomePrices") else None

    def trades(self, cid):
        """Newest real trades: [(time, price for a buyer of Yes or None, price for a seller of Yes or None)]; taker side only."""
        out = []
        for x in self._get("https://data-api.polymarket.com/v2/trades", condition=cid, limit=500, taker_only="true")["data"]:
            yes, p = x["outcome_index"] == 0 if "outcome_index" in x else x.get("outcome") == "Yes", float(x["price"])
            y = p if yes else 1 - p
            out.append((float(x["timestamp"]), y, None) if (x["side"] == "BUY") == yes else (float(x["timestamp"]), None, y))
        return out


class Lock:
    """One bot per folder. The system frees the lock when the process ends, however it ends."""

    def __init__(self, path):
        self.f = open(path, "a+")
        try:
            if os.name == "nt":
                import msvcrt
                self.f.seek(0); msvcrt.locking(self.f.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            self.f.close()
            raise SystemExit("another copy is already running in this folder")

    def release(self):
        self.f.close()


class Bot:
    def __init__(self, web, out, clock=time.time, seed=None):
        self.web, self.out, self.clock, self.rng = web, Path(out), clock, random.Random(seed)
        self.out.mkdir(parents=True, exist_ok=True)
        self.lock = Lock(self.out / "lock")
        f = self.out / "state.json"
        self.st = json.loads(f.read_text(encoding="utf-8")) if f.exists() else dict(
            start=clock(), accounts={n: A.new(n) for n in A.ACCOUNTS}, random=dict(A.new("Random"), cash=0.0), levels={}, marks={}, held={},
            minutes=0, last_minute=0, half=0, half_pick=-1, pick_at=0, picked=False, signals={}, checks=[])
        self.trim()
        self.markets, self.books, self.price, self.candle = {}, {}, {}, {c: {} for c in COINS}
        self.extreme = {}
        self.track = {c: deque(maxlen=400) for c in COINS}
        self.t = dict.fromkeys(("markets", "price", "book", "candle", "result", "trades", "price_due", "book_due"), 0.0)
        self.view, self.fresh, self.mid_rows, self.warm = {}, set(), [], False

    # ---------- files
    def log(self, name, row):
        with open(self.out / f"{name}.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")

    def trim(self):
        """After a crash the logs can be ahead of the saved state. Such rows never happened for the accounts: drop them."""
        for n in ("trades", "random", "signals"):
            f = self.out / f"{n}.jsonl"
            old = f.read_bytes() if f.exists() else b""
            keep = b"".join(x for x in old.splitlines(True) if x.endswith(b"\n") and json.loads(x)["t"] <= self.st.get("saved", 0))
            if keep != old:
                f.write_bytes(keep)

    def save(self):
        self.st["saved"] = self.clock()
        tmp = self.out / "state.tmp"
        tmp.write_text(json.dumps(self.st), encoding="utf-8")
        os.replace(tmp, self.out / "state.json")

    def attempt(self, what, f, *a):
        """A failing source is logged and skipped; the loop goes on."""
        try:
            return f(*a)
        except (requests.RequestException, ValueError, KeyError, IndexError, TypeError) as e:
            self.log("errors", dict(t=self.clock(), what=what, error=f"{type(e).__name__}: {e}"[:300]))
            return None

    # ---------- sources
    def load_markets(self, now):
        m = self.attempt("markets", self.web.markets)
        self.t["markets"] = now if m else now - 3600 + 60                 # failed: again in a minute
        if m:
            self.markets = m
            for b in self.all_bets():
                if b["cid"] in m:
                    self.st["held"][b["cid"]] = m[b["cid"]]
            f = self.out / "markets.json"                                    # names for the files in mids/
            known = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
            f.write_text(json.dumps(known | {c[:14]: {k: x[k] for k in ("cid", "q", "coin", "ty", "K", "start", "end", "ev")} for c, x in m.items()}), encoding="utf-8")
            keep = set(m) | {b["cid"] for b in self.all_bets()}
            for k in ("levels", "marks", "held"):
                self.st[k] = {c: v for c, v in self.st[k].items() if c in keep}

    def load_price(self):
        p = self.attempt("price", self.web.prices)
        now = self.clock()
        if p:
            for c, v in p.items():
                self.price[c] = (now, v)
                self.track[c].append((now, v))
                k = ("1m", now // 60 * 60)
                h, l = self.candle[c].get(k, (v, v))
                self.candle[c][k] = (max(h, v), min(l, v))
                self.extreme.pop(c, None)

    def load_candles(self, step="1m", n=3):
        for c in COINS:
            for o, h, l, cl in self.attempt("candles", self.web.candles, c, step, n) or []:
                a = self.candle[c].get((step, o), (h, l))
                self.candle[c][(step, o)] = (max(h, a[0]), min(l, a[1]))
                if step == "1m" and n > 3 and o + 60 <= self.clock():
                    self.track[c].append((o + 60, cl))
            self.candle[c] = {k: v for k, v in self.candle[c].items() if self.clock() - k[1] < 2 * R.DAY}
            self.extreme.pop(c, None)
        self.t["candle"] = self.clock()

    def before(self, coin, now, back=900):
        """Coin price `back` seconds ago; None when nothing was read within 90 seconds before that."""
        x = [(t, p) for t, p in self.track[coin] if t <= now - back]
        t, p = max(x) if x else (0, 0)
        return p if now - back - t <= 90 else None

    def touched(self, m):
        S = self.price[m["coin"]][1]
        if (m["ty"] == "reach" and S >= m["K"]) or (m["ty"] == "dip" and S <= m["K"]):
            return True
        if m["coin"] not in self.extreme:                                    # highest and lowest price from each candle on
            x = sorted((k[1], *hl) for k, hl in self.candle[m["coin"]].items())
            t, h, l = zip(*x) if x else ((), (), ())
            self.extreme[m["coin"]] = t, np.maximum.accumulate(h[::-1])[::-1], np.minimum.accumulate(l[::-1])[::-1]
        t, h, l = self.extreme[m["coin"]]
        i = bisect.bisect_left(t, m["start"])
        return i < len(t) and bool(h[i] >= m["K"] if m["ty"] == "reach" else l[i] <= m["K"])

    # ---------- fair prices
    def fit(self, now):
        """view[market] = fair Yes price, last middle price, both only as fresh as the rule allows."""
        self.view, self.fresh = {}, set()
        for c in COINS:
            t, S = self.price.get(c, (0, 0))
            if now - t > MAX_PRICE_AGE:
                continue
            self.fresh.add(c)
            use = []
            for m in self.markets.values():
                if m["coin"] != c or m["end"] - now <= R.MIN_LEFT or m["volume"] < R.FIT_VOLUME or self.touched(m):
                    continue
                L = self.st["levels"].setdefault(m["cid"], dict(v=None, t=0, mid=None, gaps=[]))
                b = self.books.get(m["tok"])
                x = B.mid(b) if b and now - self.t["book"] <= MAX_BOOK_AGE else None
                if x is not None:
                    v = float(R.implied_vol(S, m["K"], x, m["end"] - now))
                    if .1 < v < 3:
                        L.update(v=v, t=now, mid=x)
                if L["v"] and now - L["t"] <= R.VOL_AGE:
                    use.append((m, L))
            if len(use) < R.MIN_LEVELS:
                continue
            K, T = np.array([m["K"] for m, _ in use]), np.array([m["end"] - now for m, _ in use])
            vh = R.fit(S, K, [m["ty"] == "dip" for m, _ in use], T, np.array([L["v"] for _, L in use]))
            for (m, L), v, f in zip(use, vh, R.fair(S, K, vh, T)):
                if v < 4:
                    self.view[m["cid"]] = dict(fair=float(f), mid=L["mid"], usual=R.usual_gap(L["gaps"], now))

    def warm_up(self, now):
        """The level's usual gap needs 24 hours of readings. Missing ones come from Polymarket's price history, priced with the coin of that moment."""
        fitm = [m for m in self.markets.values() if m["volume"] >= R.FIT_VOLUME and m["end"] - now > R.MIN_LEFT]
        need = [m for m in fitm if m["volume"] >= R.BUY_VOLUME and R.usual_gap(self.st["levels"].get(m["cid"], {}).get("gaps", []), now) is None]
        if not need:
            return
        with ThreadPoolExecutor(6) as ex:
            H = dict(zip([m["cid"] for m in fitm], ex.map(lambda m: self.attempt("history", self.web.history, m["tok"], now - R.DAY - HALF, now), fitm)))
        close = {c: self.attempt("candles", self.web.candles, c, "5m", 400) or [] for c in {m["coin"] for m in need}}
        want = {m["cid"] for m in need}
        for i in range(47, -1, -1):
            t = (now // HALF - i) * HALF
            for c, bar in close.items():
                past = [x for x in bar if x[0] + 300 <= t]
                if not past or t - past[-1][0] > 900:
                    continue
                S, use = past[-1][3], []
                for m in fitm:
                    h = H.get(m["cid"])
                    j = bisect.bisect_right(h, (t, 2)) - 1 if h else -1
                    if m["coin"] != c or j < 0 or t - h[j][0] >= HALF or (S >= m["K"]) == (m["ty"] == "reach"):
                        continue
                    v = float(R.implied_vol(S, m["K"], h[j][1], m["end"] - t))
                    if .1 < v < 3:
                        use.append((m, v, h[j][1]))
                if len(use) < R.MIN_LEVELS:
                    continue
                K, T = np.array([m["K"] for m, _, _ in use]), np.array([m["end"] - t for m, _, _ in use])
                f = R.fair(S, K, R.fit(S, K, [m["ty"] == "dip" for m, _, _ in use], T, np.array([v for _, v, _ in use])), T)
                for (m, _, p), y in zip(use, f):
                    if m["cid"] in want:
                        L = self.st["levels"].setdefault(m["cid"], dict(v=None, t=0, mid=None, gaps=[]))
                        if all(abs(g[0] - t) > 600 for g in L["gaps"]):
                            L["gaps"].append([t, float(y - p)])
        for m in need:
            self.st["levels"].get(m["cid"], {}).get("gaps", []).sort()

    # ---------- trading on paper
    def all_bets(self):
        return [b for a in [*self.st["accounts"].values(), self.st["random"]] for b in a["bets"]]

    def signals(self, now):
        for cid, w in list(self.view.items()):
            m, b = self.markets[cid], self.books.get(self.markets[cid]["tok"])
            if not b or w["usual"] is None or m["volume"] < R.BUY_VOLUME or now >= LAST_BUY:
                continue
            S15 = self.before(m["coin"], now)
            for side in (0, 1):
                p = B.offers(b, side)[0][0]
                g = R.gap(side, w["fair"], w["usual"], p)
                if not R.LOW <= p <= R.HIGH or g < R.EDGE:
                    continue
                mv = R.move(m["ty"], side, self.price[m["coin"]][1], S15) if S15 else None
                kind = "main" if mv is not None and mv >= R.MOVE else "extra" if g >= R.EXTRA_EDGE else None
                if kind:
                    self.on_signal(m, w, side, kind, g, mv, p, now)

    def on_signal(self, m, w, side, kind, g, mv, p, now):
        why = {n: A.may_buy(a, m["cid"], side, now, kind) for n, a in self.st["accounts"].items()}
        key = f"{m['cid']}|{side}|{kind}"
        fresh = now - self.st["signals"].get(key, 0) >= HALF
        if not fresh and all(why.values()):
            return
        raw = self.attempt("book", self.web.books, [m["tok"]])               # read this book again before buying
        book, t1 = B.parse((raw or {}).get(m["tok"])), self.clock()
        if t1 - self.price[m["coin"]][0] > MAX_PRICE_AGE:
            book = None                                                      # the coin price is too old by now
        limit = min(R.max_pay(side, w["fair"], w["usual"], R.EDGE if kind == "main" else R.EXTRA_EDGE), R.HIGH)
        done = {}
        for n, a in self.st["accounts"].items():
            if why[n]:
                continue
            f = B.buy(B.offers(book, side), A.stake(a), limit, m["rate"], m["exp"], min_shares=m["min_shares"]) if book else None
            if not f or f.price < R.LOW:
                why[n] = "offer gone or too small"
                continue
            bet = A.buy(a, dict(cid=m["cid"], side=side, kind=kind, exit=A.ACCOUNTS[n]["exit"]), f, t1)
            self.st["held"][m["cid"]] = m
            done[n] = bet["id"]
            self.log("trades", dict(event="buy", account=n, bet=bet["id"], cid=m["cid"], q=m["q"], side=side, kind=kind, t=t1, shares=f.shares, price=f.price, usd=f.usd, fee=f.fee,
                                    fair=w["fair"], usual=w["usual"], mid=w["mid"], gap=g, move=mv, asked=p, reaction=t1 - now, price_age=t1 - self.price[m["coin"]][0]))
        if done:
            b0 = next(b for b in self.all_bets() if b["id"] == next(iter(done.values())))
            self.st["checks"].append(dict(cid=m["cid"], side=side, what="buy", t=t1, price=b0["price"], mid0=w["mid"], mid60=None))
        if fresh or done:
            self.st["signals"][key] = now
            self.log("signals", dict(t=now, cid=m["cid"], q=m["q"], side=side, kind=kind, gap=g, move=mv, asked=p, fair=w["fair"], usual=w["usual"], mid=w["mid"],
                                     coin=self.price[m["coin"]][1], bought=list(done), why=why, reaction=t1 - now))
            self.save()

    def random_buys(self, now):
        """4 random buys at a random moment of each half hour: what the rule is compared with."""
        half = now // HALF
        if self.st["half_pick"] != half:
            self.st.update(half_pick=half, picked=False, pick_at=max(now, half * HALF + self.rng.uniform(0, HALF - 60)))
        if self.st["picked"] or now < self.st["pick_at"] or now >= LAST_BUY:
            return
        pool = []
        for cid in self.view:
            m = self.markets[cid]; b = self.books.get(m["tok"])
            pool += [(m, b, s) for s in (0, 1) if b and m["volume"] >= R.BUY_VOLUME and R.LOW <= B.offers(b, s)[0][0] <= R.HIGH]
        if not pool:
            return
        self.st["picked"] = True
        for m, b, s in self.rng.sample(pool, min(4, len(pool))):
            f = B.buy(B.offers(b, s), 10.0, R.HIGH, m["rate"], m["exp"], min_shares=m["min_shares"])
            if f:
                self.st["held"][m["cid"]] = m
                for ex in ("24h", "smart"):
                    x = A.buy(self.st["random"], dict(cid=m["cid"], side=s, kind="random", exit=ex), f, now)
                    self.log("random", dict(event="buy", bet=x["id"], exit=ex, cid=m["cid"], side=s, t=now, shares=f.shares, price=f.price, usd=f.usd, fee=f.fee))

    def exits(self, now):
        changed = False
        for acc in [*self.st["accounts"].values(), self.st["random"]]:
            for b in list(acc["bets"]):
                m = self.markets.get(b["cid"])
                book = self.books.get(m["tok"]) if m else None
                if not book or m["coin"] not in self.fresh:                # no good read this time: decide at the next one
                    continue
                if not b["selling"]:
                    w = self.view.get(b["cid"])
                    act, b["checked"] = R.next_step(b["exit"], b["t"], b["checked"], now, (1 - 2 * b["side"]) * (w["fair"] - w["mid"]) if w else None)
                    b["selling"] = act == "sell"
                if not b["selling"] or m["end"] - now <= R.HOUR:
                    continue
                f = B.sell(B.bids(book, b["side"]), b["shares"], m["rate"], m["exp"])
                r = A.sell(acc, b, f, now)
                x = self.st["marks"].get(b["cid"])
                self.log("random" if acc is self.st["random"] else "trades", dict(r, event="sell", exit=b["exit"], fee=f.fee, mid=x))
                if acc is not self.st["random"]:
                    self.st["checks"].append(dict(cid=b["cid"], side=b["side"], what="sell", t=now, price=f.price, mid0=x, mid60=None))
                changed = True
        if changed:
            self.save()

    def payouts(self, now):
        """Bets on markets that left the open list, reached their end or were touched: ask Polymarket for the result every 5 minutes."""
        if now - self.t["result"] < 300:
            return
        self.t["result"] = now
        ask = {b["cid"] for b in self.all_bets()}
        for cid in ask:
            m = self.markets.get(cid)
            if m and now < m["end"] and not (m["coin"] in self.price and self.touched(m)):
                continue
            y = self.attempt("result", self.web.result, cid)
            if y is None:
                continue
            for acc in [*self.st["accounts"].values(), self.st["random"]]:
                for b in [b for b in acc["bets"] if b["cid"] == cid]:
                    self.log("random" if acc is self.st["random"] else "trades", dict(A.payout(acc, b, y, now), event="end", exit=b["exit"]))
            self.markets.pop(cid, None)
            self.save()

    # ---------- measuring
    def price_checks(self, now):
        """One minute after each trade: the middle price. Later: the nearest real trade on the same side within a minute."""
        for c in self.st["checks"]:
            if c["mid60"] is None and now - c["t"] >= 60:
                c["mid60"] = self.st["marks"].get(c["cid"])
        due = {c["cid"] for c in self.st["checks"] if now - c["t"] >= 300}
        if not due or now - self.t["trades"] < 600:
            return
        self.t["trades"] = now
        for cid in due:
            tr = self.attempt("trades", self.web.trades, cid)
            if tr is None:
                self.st["checks"] = [c for c in self.st["checks"] if c["cid"] != cid or now - c["t"] < R.DAY]      # give up after a day
                continue
            for c in [c for c in self.st["checks"] if c["cid"] == cid and now - c["t"] >= 300]:
                # our buy of Yes and our sale of No both take the price of Yes sellers
                i = 1 if (c["side"] == 0) == (c["what"] == "buy") else 2
                near = [(abs(x[0] - c["t"]), x[i]) for x in tr if x[i] is not None and abs(x[0] - c["t"]) <= 60]
                real = (min(near)[1] if c["side"] == 0 else 1 - min(near)[1]) if near else None
                self.log("checks", dict(c, real=real))
                self.st["checks"].remove(c)

    def minute(self, now):
        n = int(now // 60)
        if n == self.st["last_minute"]:
            return
        self.st["last_minute"], self.st["minutes"] = n, self.st["minutes"] + 1
        self.mid_rows.append(dict(t=now, coin={c: v[1] for c, v in self.price.items()},
                                  book={m["cid"][:14]: [b["bids"][0][0], b["asks"][0][0]] for m in self.markets.values() if (b := self.books.get(m["tok"]))}))
        for a in self.st["accounts"].values():
            A.new_day(a, self.st["marks"], now)
            A.check_stop(a, self.st["marks"])
        if n % 10 == 0:
            self.flush_mids()
        self.st["signals"] = {k: t for k, t in self.st["signals"].items() if now - t < R.DAY}
        self.save()

    def flush_mids(self):
        (self.out / "mids").mkdir(exist_ok=True)
        days = {}
        for r in self.mid_rows:
            days.setdefault(datetime.fromtimestamp(r["t"], timezone.utc).strftime("%Y%m%d"), []).append(json.dumps(r, separators=(",", ":")) + "\n")
        for day, rows in days.items():
            with gzip.open(self.out / "mids" / f"{day}.jsonl.gz", "at", encoding="utf-8") as f:
                f.writelines(rows)
        self.mid_rows = []

    def half_hour(self, now):
        h = int(now // HALF)
        if h == self.st["half"]:
            return
        self.st["half"] = h
        for cid, w in self.view.items():
            L = self.st["levels"][cid]
            if now - L["t"] <= R.VOL_AGE:
                L["gaps"] = [g for g in L["gaps"] if now - g[0] <= R.DAY + HALF] + [[now, w["fair"] - w["mid"]]]
        f, sells = self.out / "balance.csv", {}
        for m in self.markets.values():
            b = self.books.get(m["tok"])
            if b:
                sells[m["cid"]] = b
        first = not f.exists()
        with open(f, "a", newline="", encoding="utf-8") as g:
            w = csv.writer(g)
            if first:
                w.writerow(["time", "account", "cash", "open_bets", "at_middle_price", "if_sold_now"])
            for n, a in self.st["accounts"].items():
                now_ = a["cash"] + sum((B.sell(B.bids(sells[b["cid"]], b["side"]), b["shares"], 0, 1).usd if b["cid"] in sells else b["shares"] * b["price"]) for b in a["bets"])
                w.writerow([datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), n, round(a["cash"], 2), len(a["bets"]), round(A.value(a, self.st["marks"]), 2), round(now_, 2)])

    # ---------- loop
    def start(self):
        self.load_markets(self.clock())
        self.load_candles("5m", 577)
        self.load_candles("1m", 30)
        self.load_price()
        self.save()

    def tick(self):
        now = self.clock()
        if now - self.t["markets"] >= 3600:
            self.load_markets(now)
        if now >= self.t["price_due"]:                                       # counted from the start of a read, so slow answers do not add up
            self.t["price_due"] = now + PRICE_EVERY - .5
            self.load_price()
        if now - self.t["candle"] >= 60:
            self.load_candles()
        if now < self.t["book_due"] or not self.markets:
            return
        self.t["book_due"] = now + BOOK_EVERY - .5
        if not self.warm:
            self.warm = True
            self.warm_up(self.clock())
            self.load_price()
        raw = self.attempt("books", self.web.books, [m["tok"] for m in self.markets.values()])
        now = self.clock()
        if raw:
            self.t["book"] = now
            self.books = {k: b for k, v in raw.items() if (b := B.parse(v))}
            for m in self.markets.values():
                b = self.books.get(m["tok"])
                if b:
                    self.st["marks"][m["cid"]] = (b["bids"][0][0] + b["asks"][0][0]) / 2
            self.fit(now)
            if self.fresh:                                                   # at least one coin with a fresh price
                self.minute(now)
                self.signals(now)
                self.exits(now)
                self.random_buys(now)
                self.half_hour(now)
        self.payouts(now)
        self.price_checks(now)

    def run(self, until, sleep=time.sleep):
        self.start()
        while self.clock() < min(until, END):
            t = self.clock()
            self.tick()
            sleep(max(.2, PRICE_EVERY - (self.clock() - t)))
        self.flush_mids()
        self.save()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run"])
    ap.add_argument("--hours", type=float, default=5.4)
    ap.add_argument("--out", default="paper_cheap")
    a = ap.parse_args()
    bot = Bot(Web(), a.out)
    try:
        bot.run(time.time() + a.hours * 3600)
    except KeyboardInterrupt:
        bot.save()
