"""Which markets to record, from Gamma events."""
from __future__ import annotations

import json
from datetime import datetime


def _ts(s) -> float | None:
    if not s:
        return None
    s = s.replace("Z", "+00:00")
    return datetime.fromisoformat(s + ":00" if s.endswith("+00") else s).timestamp()


def _list(x) -> list:
    return json.loads(x) if isinstance(x, str) else (x or [])


def parse_events(events: list, now: float, lookback_h: float, horizon_h: float) -> list[dict]:
    rows = []
    for e in events:
        for m in e.get("markets") or []:
            toks = _list(m.get("clobTokenIds"))
            start = _ts(m.get("gameStartTime")) or _ts(e.get("startTime"))
            if m.get("closed") or len(toks) != 2 or start is None:
                continue
            if not now - lookback_h * 3600 <= start <= now + horizon_h * 3600:
                continue
            rows.append({
                "condition_id": m["conditionId"], "slug": m.get("slug"), "event_id": e.get("id"),
                "event_slug": e.get("slug"), "parent_event_id": e.get("parentEventId"), "game_id": e.get("gameId"),
                "title": e.get("title"), "tags": [t.get("slug") for t in e.get("tags") or []],
                "question": m.get("question"), "type": m.get("sportsMarketType"), "line": m.get("line"),
                "tokens": toks, "outcomes": _list(m.get("outcomes")), "game_start": start,
                "seconds_delay": m.get("secondsDelay"), "fee_rate": (m.get("feeSchedule") or {}).get("rate"),
                "fees_enabled": m.get("feesEnabled"), "neg_risk": m.get("negRisk"),
                "clear_on_start": m.get("clearBookOnStart"), "fallback": m.get("fallbackResolutionType"),
                "tick": m.get("orderPriceMinTickSize"), "min_size": m.get("orderMinSize"),
                "optic_fixture": (m.get("marketMetadata") or {}).get("opticOddsFixtureId"),
                "volume24h": m.get("volume24hr"),
            })
    return rows


def plan_subscriptions(shards: list[set], wanted, cap: int) -> dict[int, set]:
    """Tokens to add per shard index; indexes past the end are new shards."""
    have = set().union(*shards) if shards else set()
    new = [t for t in (sorted(wanted) if isinstance(wanted, set) else wanted) if t not in have]
    plan: dict[int, set] = {}
    i, free = 0, 0
    while new:
        free = cap - (len(shards[i]) if i < len(shards) else 0)
        if free > 0:
            plan[i] = set(new[:free])
            new = new[free:]
        i += 1
    return plan
