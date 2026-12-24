"""Order book arithmetic for the cheap-level paper test. Books are kept for the Yes token; the No side is its mirror (price 1 - p)."""
from dataclasses import dataclass

MIN_USD, MIN_SHARES = 5.0, 5.0


@dataclass
class Fill:
    shares: float
    usd: float                                          # without the fee
    fee: float

    @property
    def price(self):
        return self.usd / self.shares


def parse(raw):
    """{"bids": [(price, shares)], "asks": [...]}, best first; None when a side is empty or the prices cross."""
    if not raw:
        return None
    b, a = ([(float(x["price"]), float(x["size"])) for x in raw.get(k) or [] if float(x["size"]) > 0] for k in ("bids", "asks"))
    b.sort(reverse=True); a.sort()
    return {"bids": b, "asks": a} if a and b and b[0][0] < a[0][0] else None


def offers(book, side):
    return list(book["asks"]) if side == 0 else [(1 - p, s) for p, s in book["bids"]]


def bids(book, side):
    return list(book["bids"]) if side == 0 else [(1 - p, s) for p, s in book["asks"]]


def mid(book, widest=.04):
    b, a = book["bids"][0][0], book["asks"][0][0]
    return (a + b) / 2 if a - b <= widest + 1e-9 else None


def fee(p, shares, rate, exp):
    return shares * rate * (p * (1 - p)) ** exp


def buy(offers_, usd, limit, rate, exp, min_usd=MIN_USD, min_shares=MIN_SHARES):
    """Takes offers up to `usd` dollars and `limit` price. None when what is left to take is too small."""
    n = cost = f = 0.0
    for p, s in offers_:
        if p > limit + 1e-9 or usd - cost < 1e-9:
            break
        k = min(s, (usd - cost) / p)
        n, cost, f = n + k, cost + k * p, f + fee(p, k, rate, exp)
    return Fill(n, cost, f) if cost >= min_usd - 1e-9 and n >= min_shares - 1e-9 else None


def sell(bids_, shares, rate, exp):
    n = got = f = 0.0
    for p, s in bids_:
        k = min(s, shares - n)
        if k <= 1e-9:
            break
        n, got, f = n + k, got + k * p, f + fee(p, k, rate, exp)
    return Fill(n, got, f) if n > 0 else None
