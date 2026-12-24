"""Turn Polymarket's raw answers into plain rows. No network here.

Prices are stored as the YES price. The YES and NO books are one book seen from two sides: selling No at 96c
hits the same resting orders as buying Yes at 4c. One trade arrives as one taker row and one or more maker rows;
their sizes are equal in total, so later code must use one role only.
"""
import json
from collections import Counter
from datetime import datetime, timezone

TAGS = ("Geopolitics", "Weather", "Crypto", "Sports", "Esports", "Elections", "Politics", "Finance", "Economy",
        "Economics", "Tech", "Mentions", "Culture", "Pop Culture")
SAME = {"esports": "sports", "economy": "economics", "pop culture": "culture"}


def _list(value):
    return json.loads(value) if isinstance(value, str) else (value or [])


def epoch(text):
    """Seconds since 1970 for '2026-04-29T12:00:00Z' and '2026-04-29 06:53:02+00', or None."""
    if not text:
        return None
    text = text.replace("Z", "+00:00").replace(" ", "T")
    if text[-3] == "+":
        text += ":00"
    when = datetime.fromisoformat(text)
    return int((when if when.tzinfo else when.replace(tzinfo=timezone.utc)).timestamp())


def _category(m):
    if m.get("feeType"):
        return m["feeType"].split("_fees")[0], "fee_type"
    labels = {t.get("label", "").lower() for t in m.get("tags") or []}
    for tag in TAGS:
        if tag.lower() in labels:
            return SAME.get(tag.lower(), tag.lower()), "tags"
    return "unknown", "none"


def _fee(m):
    if m.get("feesEnabled") is False:
        return 0.0
    rate = (m.get("feeSchedule") or {}).get("rate")
    return None if rate is None else float(rate)


def parse_market(m):
    names = [str(x).strip().lower() for x in _list(m.get("outcomes"))]
    tokens = [str(x) for x in _list(m.get("clobTokenIds"))]
    prices = [float(x) for x in _list(m.get("outcomePrices"))]
    yes_no = sorted(names) == ["no", "yes"] and len(tokens) == 2
    yes = names.index("yes") if yes_no else None
    final = len(prices) == 2 and prices in ([0.0, 1.0], [1.0, 0.0], [0.5, 0.5])
    state = "open" if not m.get("closed") else "resolved" if final else "closed_no_result"
    event = (m.get("events") or [{}])[0].get("id")
    category, source = _category(m)
    return {
        "market_id": int(m["id"]), "condition_id": m.get("conditionId"), "question": m.get("question"),
        "is_yes_no": yes_no, "yes_index": yes,
        "yes_token": tokens[yes] if yes_no else None, "no_token": tokens[1 - yes] if yes_no else None,
        "event_id": str(event) if event else f"market-{m['id']}", "neg_risk": bool(m.get("negRisk")),
        "category": category, "category_source": source, "tags": "|".join(t.get("label", "") for t in m.get("tags") or []),
        "state": state, "yes_payout": prices[yes] if yes_no and state == "resolved" else None,
        "created_ts": epoch(m.get("createdAt")), "start_ts": epoch(m.get("startDate")), "end_ts": epoch(m.get("endDate")),
        "game_start_ts": epoch(m.get("gameStartTime")), "closed_ts": epoch(m.get("closedTime")),
        "fee_rate": _fee(m), "volume_shares": float(m.get("volumeNum") or 0), "tick": m.get("orderPriceMinTickSize"),
        "min_shares": m.get("orderMinSize"),
    }


def resolution_price(raw):
    """The resolver writes 1e18 for Yes, 0 for No and 5e17 for 50/50. Anything else is not a result."""
    return {"0": 0.0, "1000000000000000000": 1.0, "500000000000000000": 0.5}.get(raw)


def _key(r):
    return (r["transaction_hash"], r["proxy_wallet"], r["side"], r["token_id"], r["price"], r["size"], r["timestamp"])


def parse_trades(rows, taker_rows, yes_index):
    """Rows of one market in their given order. `taker_rows` is the same feed asked with taker_only=true."""
    takers, out = Counter(map(_key, taker_rows)), []
    for r in rows:
        if r["outcome_index"] not in (0, 1):
            raise ValueError(f"trade with unknown outcome in {r['transaction_hash']}")
        taker = takers[_key(r)] > 0
        takers[_key(r)] -= taker
        is_yes = r["outcome_index"] == yes_index
        out.append({"ts": int(r["timestamp"]), "yes_price": float(r["price"]) if is_yes else round(1 - float(r["price"]), 6),
                    "size": float(r["size"]), "buys_yes": (r["side"] == "BUY") == is_yes,
                    "role": "taker" if taker else "maker", "tx": r["transaction_hash"]})
    return out
