"""Stock, index, metal and energy price markets of Polymarket: which asset, which level, which rule (2026-12-22). Reads public data only.

kinds: hit_high / hit_low (price touches a level before the end), above (closes above a level), updown (closes above the previous close)."""
from __future__ import annotations

import re

# ticker in the question -> asset. SPX settles on the index, SPY on the fund; both follow the same live price.
TICKER = {"WTI": "CL", "CL": "CL", "NG": "NATGAS", "XAUUSD": "XAU", "GC": "XAU", "XAGUSD": "XAG", "SI": "XAG", "SPY": "SPY", "SPX": "SPX", "QQQ": "QQQ"}
STOCKS = {"EWY": "ewy", "NVDA": "nvidia", "TSLA": "tesla", "AAPL": "apple", "META": "meta", "MSFT": "microsoft", "AMZN": "amazon", "GOOGL": "google", "MU": "micron",
          "PLTR": "palantir", "COIN": "coinbase", "HOOD": "robinhood", "NFLX": "netflix", "RKLB": "rocket lab", "MSTR": "microstrategy", "SKHY": "sk hynix"}
TICKER |= {t: t for t in STOCKS}
NAME = {n: t for t, n in STOCKS.items()}
# asset -> Hyperliquid market (dex xyz): free live prices with no region block. SP500 and XYZ100 are index levels, not fund prices.
HL_COIN = {"CL": "CL", "NATGAS": "NATGAS", "XAU": "GOLD", "XAG": "SILVER", "SPY": "SP500", "SPX": "SP500", "QQQ": "XYZ100"} | {t: t for t in STOCKS}

_NUM = r"\$?([\d,]+(?:\.\d+)?)"
_TICK = re.compile(r"\(([A-Z]{1,6})\)")
_HIT = re.compile(r"\bhit \((HIGH|LOW)\) " + _NUM + r"(?![\d.]*[%TBMk])", re.I)
_REACH = re.compile(r"^Will (.+?) (reach|dip to) " + _NUM + r" (?:in|by|on|week)\b", re.I)
_ABOVE = re.compile(r"\b(?:closes?|finish week of .+?) above " + _NUM + r"(?![\d.]*[%TBMk])", re.I)
_UPDOWN = re.compile(r"\) Up or Down on [A-Z][a-z]+ \d+", re.I)


def parse_question(q: str) -> tuple[str, str, float | None] | None:
    """(asset, kind, level) of a market question, None when it is not one of these markets."""
    q = str(q)
    t = _TICK.search(q)
    asset = next((TICKER[x] for x in _TICK.findall(q) if x in TICKER), None)
    num = lambda s: float(s.replace(",", ""))
    if asset and (m := _HIT.search(q)):
        return asset, "hit_" + m[1].lower(), num(m[2])
    if asset and (m := _ABOVE.search(q)):
        return asset, "above", num(m[1])
    if asset and _UPDOWN.search(q):
        return asset, "updown", None
    if (m := _REACH.search(q)) and not (t and asset is None):
        asset = asset or NAME.get(re.sub(r"\s*\(.*?\)", "", m[1]).strip().lower())
        if asset:
            return asset, "hit_high" if m[2].lower() == "reach" else "hit_low", num(m[3])
    return None
