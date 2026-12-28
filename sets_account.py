"""Four $500 paper accounts that buy range sets at real offers and wait for the missing sides. No internet access, no real orders.

A: starts when the last real prices of a set are at least 1c too cheap. B: the same, but the first side must also be 1c under the Binance fair price.
C: starts at random moments with B's rule for the first side. D (added later on 2026-12-24): A, and Yes + No of the same market held in complete sets
are swapped for $1, so the cash is free before noon. The engine moves in whole seconds: signal, then a purchase one second later.
"""
from __future__ import annotations

import math
import random
from collections import defaultdict

from sets_rule import Vol, fair, fee

BANK, STOP = 500., 250.
START_GAP, FINISH, CHEAP = .01, .002, .01
AGE, COOL, WAIT = 60, 600, 4 * 3600
DAY, LAST_START, LAST_WAIT = 86400, 1800, 300
MOST, LEAST = 20, 5
DELAY, SPOT_AGE = 1, 15
MERGE_WAIT = 60                                             # seconds between a complete set and its merge
RULES = {"A": dict(random=False, cheap=False), "B": dict(random=False, cheap=True), "C": dict(random=True, cheap=True), "D": dict(random=False, cheap=False, merge=True)}
STOPPED = {"C", "D"}                                        # stopped on 2026-12-28 at the owner's request: no new sets, sets already bought run to their payout
E = 1e-9


class Book:
    """Order book of the Yes token. An offer to buy Yes at 30c is also an offer to sell No at 70c."""

    def __init__(self, used: dict | None = None):
        self.b, self.a, self.ok = {}, {}, False
        self.used = {n: {(x[0], x[1]): x[2] for x in v} for n, v in (used or {}).items()}

    def full(self, bids: list, asks: list) -> None:
        self.b, self.a, self.ok = {p: s for p, s in bids if s > 0}, {p: s for p, s in asks if s > 0}, True
        for u in self.used.values():
            for k in list(u):
                self._cap(u, k)

    def _cap(self, u: dict, k: tuple) -> None:
        u[k] = min(u[k], (self.b if k[0] == "b" else self.a).get(k[1], 0))
        if u[k] <= 0:
            del u[k]

    def change(self, side: str, p: float, size: float) -> None:
        d = self.b if side == "b" else self.a
        if size > 0:
            d[p] = size
        else:
            d.pop(p, None)
        for u in self.used.values():
            if (side, p) in u:
                self._cap(u, (side, p))

    def lost(self) -> None:
        self.ok = False

    def _side(self, name: str, d: str, best_low: bool, flip: bool) -> list:
        """[(price for us, shares this account has not used yet, key)], best first."""
        if not self.ok:
            return []
        u = self.used.get(name, {})
        z = sorted((self.a if d == "a" else self.b).items(), reverse=not best_low)
        return [(1 - p if flip else p, s - u.get((d, p), 0), (d, p)) for p, s in z if s - u.get((d, p), 0) > E]

    def offers(self, name: str, y: int) -> list:            # where we buy outcome y
        return self._side(name, "a", True, False) if y == 0 else self._side(name, "b", False, True)

    def bids(self, name: str, y: int) -> list:              # where we sell outcome y
        return self._side(name, "b", False, False) if y == 0 else self._side(name, "a", True, True)

    def use(self, name: str, key: tuple, n: float) -> None:
        u = self.used.setdefault(name, {})
        u[key] = u.get(key, 0) + n


class Engine:
    def __init__(self, state: dict | None = None, seed: int | None = None):
        s = state or {}
        self.now, self.sec = s.get("now", 0.), s.get("sec", 0)
        self.acc = s.get("acc") or {}
        for n in RULES:                                     # an account added later starts now
            self.acc.setdefault(n, dict(cash=BANK, sets=[], starts={}, n={}, done=0., next=1, began=self.now))
        self.last = {tuple(k): tuple(v) for k, v in s.get("last", [])}
        self.vol = {tuple(k): Vol(v) for k, v in s.get("vol", [])}
        self.books = {k: Book(u) for k, u in s.get("used", {}).items()}
        self.spots, self.M, self.S, self.by, self.touched = {}, {}, {}, defaultdict(list), {}
        self.rng, self.log = random.Random(seed), []
        self.watch(s.get("markets", []), s.get("sets", []))

    # ---------------------------------------------------------------- input
    def watch(self, markets: list, sets: list) -> None:
        """Markets and sets of today. Sets that an account still holds are kept."""
        for m in markets:
            self.M[m["id"]] = m
            self.books.setdefault(m["id"], Book())
        for s in sets:
            self.S[s["key"]] = s
        held = {x["key"] for a in self.acc.values() for x in a["sets"]}
        self.S = {k: s for k, s in self.S.items() if k in held or s["end"] > self.now}
        keep = {i for s in self.S.values() for i, _ in s["legs"]}
        self.M = {k: m for k, m in self.M.items() if k in keep}
        self.books = {k: b for k, b in self.books.items() if k in keep}
        self.last = {k: v for k, v in self.last.items() if k[0] in keep}
        self.vol = {k: v for k, v in self.vol.items() if k[1] > self.now}
        self.by = defaultdict(list)
        for s in self.S.values():
            for i, y in s["legs"]:
                self.by[i, y].append(s["key"])
        for a in self.acc.values():
            a["starts"] = {k: t for k, t in a["starts"].items() if k in self.S and t > self.now - COOL}

    def spot(self, t: float, coin: str, price: float) -> None:
        self.step(t)
        self.spots[coin] = (t, price)

    def price(self, coin: str) -> float | None:
        t, p = self.spots.get(coin, (-1e9, None))
        return p if self.now - t <= SPOT_AGE else None

    def trade(self, t: float, i: str, y: int, p: float) -> None:
        self.step(t)
        m = self.M.get(i)
        if not m:
            return
        self.last[i, y] = (int(t), p)
        if m["kind"] == "above":
            self.vol.setdefault((m["coin"], m["end"]), Vol()).add(t, p if y == 0 else 1 - p, m["lo"], self.price(m["coin"]), m["end"])
        for k in self.by[i, y]:
            self.touched[k] = None

    # ---------------------------------------------------------------- clock
    def step(self, t: float) -> None:
        self.now = max(self.now, t)
        s = int(self.now)
        if s > self.sec:
            if self.touched and self.sec:
                for k in list(self.touched):
                    self.start(self.sec, self.S[k]) if k in self.S else None
            self.touched = {}
            self.sec = s
            for n, a in self.acc.items():
                for x in list(a["sets"]):
                    self.move(s, n, a, x)
                if RULES[n].get("merge"):
                    self.merge(s, n, a)

    def rates(self, s: dict) -> list:
        return s["rates"]

    def fair(self, s: dict, t: float) -> list | None:
        v = self.vol.get((s["coin"], s["end"]))
        return fair(s, self.price(s["coin"]), v.at(t) if v else None, t)

    def start(self, t: int, s: dict) -> None:
        if not s["end"] - DAY < t <= s["end"] - LAST_START:
            return
        P = [self.last.get(leg) for leg in map(tuple, s["legs"])]
        if any(p is None or t - p[0] > AGE for p in P):
            return
        P = [p for _, p in P]
        cost, pay = sum(p + fee(p, r) for p, r in zip(P, s["rates"])), s["pay"]
        for n, a in self.acc.items():
            if n in STOPPED:
                continue
            rnd = RULES[n]["random"]
            if not (pay < cost <= pay + .02 if rnd else cost <= pay - START_GAP + E) or t < a["starts"].get(s["key"], -1e9) + COOL:
                continue
            if rnd and self.rng.random() > .25:
                continue
            a["starts"][s["key"]] = t
            cut = max(0., cost - (pay - START_GAP)) / len(P)
            if min(P) - cut <= .002 or self.worth(a) < STOP:
                continue
            self.count(a, "starts")
            a["sets"].append(dict(n=a["next"], key=s["key"], t=t, until=min(t + WAIT, s["end"] - LAST_WAIT), lim=[p - cut for p in P], size=0, sh=[0] * len(P), cost=[0.] * len(P), back=0., sig=0, state="wait", first=0, paid=[None] * len(P)))
            a["next"] += 1

    @staticmethod
    def count(a: dict, k: str, v: float = 1) -> None:
        a["n"][k] = a["n"].get(k, 0) + v

    @staticmethod
    def worth(a: dict) -> float:                            # open bets at cost
        return a["cash"] + sum(sum(x["cost"]) for x in a["sets"])

    @staticmethod
    def free(a: dict, S: dict) -> float:
        """Cash that is not needed to finish the sets already begun."""
        return a["cash"] - sum(max(0., x["size"] * S[x["key"]]["pay"] - sum(x["cost"])) for x in a["sets"] if x["state"] == "wait" and x["size"])

    # ---------------------------------------------------------------- one set
    def room(self, x: dict, s: dict, q: int, f: list | None, cheap: bool):
        """Test for a price of side q: may we buy at p?"""
        r = s["rates"][q]
        if not x["size"]:
            if cheap and f is None:
                return lambda p: False
            top = min(x["lim"][q], f[q] - CHEAP) if cheap else x["lim"][q]
            return lambda p: p <= top + E
        rest = s["pay"] - FINISH - sum(x["cost"][j] / x["sh"][j] if x["sh"][j] else x["lim"][j] + fee(x["lim"][j], s["rates"][j]) for j in range(len(x["sh"])) if j != q)
        return lambda p: p + fee(p, r) <= rest + E

    def can(self, n: str, a: dict, x: dict, s: dict, q: int, f: list | None) -> tuple:
        """(whole shares we may buy of side q now, the offers)."""
        i, y = s["legs"][q]
        ok = self.room(x, s, q, f, RULES[n]["cheap"])
        O = [o for o in self.books[i].offers(n, y) if 0 < o[0] < 1 and ok(o[0])] if i in self.books else []
        have = math.floor(sum(o[1] for o in O) + 1e-6)
        if not x["size"]:
            k = min(MOST, have, math.floor(self.free(a, self.S) / s["pay"] + E))
            return (k if k >= LEAST else 0), O
        need = x["size"] - x["sh"][q]
        k = min(need, have)
        if 0 < need - k < LEAST:                            # never leave a rest too small to order
            k = need - LEAST
        return (k if k >= LEAST else 0), O

    def move(self, t: int, n: str, a: dict, x: dict) -> None:
        s = self.S[x["key"]]
        if n in STOPPED and not x["size"]:                  # begun, but nothing bought
            a["sets"].remove(x)
            return
        if x["state"] == "wait":
            if t >= x["until"]:
                if not x["size"]:
                    a["sets"].remove(x)
                    return
                x["state"], x["sig"] = "sell", t
                return
            f = self.fair(s, t) if RULES[n]["cheap"] and not x["size"] else None
            if not x["sig"]:
                x["sig"] = t if any(self.can(n, a, x, s, q, f)[0] for q in range(len(x["sh"])) if not x["size"] or x["sh"][q] < x["size"]) else 0
            elif t >= x["sig"] + DELAY:
                x["sig"], bought = 0, False
                for q in range(len(x["sh"])):
                    if x["size"] and x["sh"][q] >= x["size"]:
                        continue
                    k, O = self.can(n, a, x, s, q, f)
                    if k:
                        self.buy(t, n, a, x, s, q, k, O)
                        bought = True
                if not bought:
                    self.count(a, "missed")
                elif all(v == x["size"] for v in x["sh"]):
                    x["state"], x["held"] = "hold", t
                    self.count(a, "full")
        elif x["state"] == "sell" and t >= x["sig"] + DELAY:
            keep, left = min(x["sh"]), 0
            for q in range(len(x["sh"])):
                if x["sh"][q] - keep >= LEAST and t < s["end"]:  # after the end only the payout counts
                    self.sell(t, n, a, x, s, q, x["sh"][q] - keep)
                left += x["sh"][q] - keep >= LEAST
            if not left or t >= s["end"]:
                x["state"], x["held"] = "hold", t
                self.count(a, "single")
                self.finish(t, n, a, x)

    def buy(self, t, n, a, x, s, q, k, O) -> None:
        i, y = s["legs"][q]
        cost, left, r, f = 0., k, s["rates"][q], self.fair(s, t)
        for p, size, key in O:
            z = min(left, size)
            self.books[i].use(n, key, z)
            cost, left = cost + z * (p + fee(p, r)), left - z
            if left <= E:
                break
        if not x["size"]:
            x["size"], x["first"] = k, t
        x["sh"][q] += k
        x["cost"][q] += cost
        a["cash"] -= cost
        self.count(a, "buys")
        self.note(t, n, x, "buy", s, q, k, cost / k, f[q] if f else None)

    def sell(self, t, n, a, x, s, q, k) -> None:
        i, y = s["legs"][q]
        got, left, r = 0., k, s["rates"][q]
        O = self.books[i].bids(n, y) if i in self.books else []
        most = math.floor(sum(o[1] for o in O) + 1e-6)
        if most < left:                                     # sell what is possible now, the rest at the next offers
            left = k = most if left - most >= LEAST else k - LEAST
        if k < LEAST:
            return
        for p, size, key in O:
            z = min(left, size)
            self.books[i].use(n, key, z)
            got, left = got + z * (p - fee(p, r)), left - z
            if left <= E:
                break
        c = x["cost"][q] / x["sh"][q] * k
        x["sh"][q] -= k
        x["cost"][q] -= c
        x["back"] += got - c                                # result of the shares sold; the rest stays at cost
        a["cash"] += got
        self.count(a, "single_cost", got - c)
        self.note(t, n, x, "sell", s, q, k, got / k, None, got - c)

    def merge(self, t, n, a) -> None:
        """Swap Yes + No of the same market for $1. Only shares that would be kept until the payout anyway, so the final result stays the same."""
        P = defaultdict(list)
        for x in a["sets"]:
            s = self.S[x["key"]]
            if x["state"] == "hold" and t >= x["held"] + MERGE_WAIT and t < s["end"]:
                for q, (i, y) in enumerate(s["legs"]):
                    if x["sh"][q] and x["paid"][q] is None:
                        P[i, y].append((x, q))
        for i in [i for i, y in P if y == 0 and (i, 1) in P]:
            two, total = (P[i, 0], P[i, 1]), 0
            while two[0] and two[1]:
                pair = [z[0] for z in two]
                k = min(x["sh"][q] for x, q in pair)
                c = [x["cost"][q] / x["sh"][q] * k for x, q in pair]
                for (x, q), own, z in zip(pair, c, two):     # both sides share the gain of the pair equally
                    x["sh"][q] -= k
                    x["cost"][q] = x["cost"][q] - own if x["sh"][q] else 0.
                    x["back"] += (k - sum(c)) / 2
                    if not x["sh"][q]:
                        z.pop(0)
                total += k
            a["cash"] += total
            self.count(a, "merges")
            self.count(a, "merged", total)
            self.log.append(dict(t=int(t), account=n, set="", what="merge", bet="Yes + No " + self.M[i]["question"], shares=total, price=1., fair=None, profit=None, waited=None, end=int(self.M[i]["end"])))
        if P:
            for x in list(a["sets"]):
                self.finish(t, n, a, x)

    # ---------------------------------------------------------------- payout
    def settle(self, t: float, i: str, yes: float) -> None:
        for n, a in self.acc.items():
            for x in list(a["sets"]):
                s = self.S[x["key"]]
                for q, (j, y) in enumerate(s["legs"]):
                    if j == i and x["paid"][q] is None and x["state"] == "hold":
                        x["paid"][q] = v = x["sh"][q] * (yes if y == 0 else 1 - yes)
                        a["cash"] += v
                        x["back"] += v - x["cost"][q]
                        x["cost"][q] = 0.
                self.finish(t, n, a, x)

    def finish(self, t, n, a, x) -> None:
        if x["state"] == "hold" and all(p is not None or not k for p, k in zip(x["paid"], x["sh"])):
            a["done"] += x["back"]
            a["sets"].remove(x)
            self.note(t, n, x, "done", self.S[x["key"]], None, x["size"], None, None, x["back"])

    def note(self, t, n, x, what, s, q, k, price, f=None, profit=None) -> None:
        self.log.append(dict(t=int(t), account=n, set=x["n"], what=what, bet="" if q is None else ("Yes " if s["legs"][q][1] == 0 else "No ") + self.M[s["legs"][q][0]]["question"], shares=k, price=price, fair=f, profit=profit, waited=int(t - x["t"]), end=int(s["end"])))

    def now_value(self, a: dict, n: str) -> float:
        """Account value if every open share were sold to the offers of this moment (0 where nobody buys)."""
        v = a["cash"]
        for x in a["sets"]:
            s = self.S[x["key"]]
            for q, (i, y) in enumerate(s["legs"]):
                left = x["sh"][q] if x["paid"][q] is None else 0
                for p, size, _ in self.books[i].bids("", y) if left and i in self.books else []:
                    z = min(left, size)
                    v, left = v + z * (p - fee(p, s["rates"][q])), left - z
                    if left <= E:
                        break
        return v

    def dump(self) -> dict:
        return dict(now=self.now, sec=self.sec, acc=self.acc, last=[[list(k), list(v)] for k, v in self.last.items()], vol=[[list(k), v.p] for k, v in self.vol.items()],
                    used={k: {n: [[*key, z] for key, z in u.items()] for n, u in b.used.items() if u} for k, b in self.books.items()}, markets=list(self.M.values()), sets=list(self.S.values()))
