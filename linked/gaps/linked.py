"""B2: finds pairs of open markets in different events where A = Yes forces B = Yes, and checks their texts.
python -m gaps.linked   writes data/pairs.jsonl and gaps/B2_pairs.md from data/open_events.jsonl.gz"""
import calendar
import difflib
import gzip
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT, ET = Path(__file__).resolve().parents[1], ZoneInfo("America/New_York")
MONTHS = [x.lower() for x in calendar.month_name][1:]
MON = "(" + "|".join(MONTHS) + ")"
DATE = rf"{MON}\s+(\d{{1,2}})(?:st|nd|rd|th)?(?:,?\s*(20\d\d))?"
DEADLINE = re.compile(rf"\b(?:by|before)\s+(?:the\s+)?(end of\s+)?(?:{DATE}|{MON}(?:\s+(20\d\d))?|(20\d\d))(?=\W*$|\?|\s)|\bin\s+(20\d\d)(?=\?|\s*$)")
SKIP = re.compile(r"\b(no|not|never|remains?|stays?|still|without|only|exactly|between|from|through|until|first|last|next|least|most|largest|best|lowest|highest|how many|average|total|"
                  r"end of|in a row|second|third|top|rate|inflation|gdp|same)\b|n't|#\d")
PRICE = re.compile(r"^will (?:the price of )?(?P<asset>.+?) (?P<verb>reach|hit|dip to|(?:be|close) (?:above|below))\s*(?P<side1>\((?:high|low)\))?\s*\$?(?P<num>\d[\d,]*(?:\.\d+)?)\s?"
                   r"(?P<unit>k|m|b|t|%|million|billion|trillion)?\+?\s*(?P<side2>\((?:high|low)\))?\s+(?P<when>.+?)\??$")
UNIT = {"k": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "billion": 1e9, "t": 1e12, "trillion": 1e12}
HALF = re.compile(r"50\s*[-/]\s*50|0\.5\b|50%\s*/\s*50%")
CREATED = re.compile(r"creation|created|between .{0,60}\band\b", re.I)
WORDS = {"deadline": "A has the earlier deadline. If it happens before that date, it has also happened before the later date of B.",
         "level": "Both ask about the same number at the same time. A needs the harder number, so B is met whenever A is met.",
         "price": "A needs its price inside a time window that lies completely inside the window of B, at the same or a harder level. The same price move also settles B.",
         "stage": "The team can only get the place in A by also getting the place in B (same competition and season)."}

U = r"uefa champions league|uefa europa league|uefa conference league"
STAGES = [  # (competition, place, pattern with the team as group 1)
    *[(c, s, rf"^(.+?) {p}$") for c in U.split("|") for s, p in (
        ("champion", rf"win the 20\d\d-\d\d {c}(?: championship)?"), ("runner-up", rf"finish as runner-up in the 20\d\d-\d\d {c}"), ("final", rf"reach the 20\d\d {c} final"),
        ("semifinal", rf"reach the 20\d\d {c} semifinal"), ("quarterfinal", rf"reach the 20\d\d {c} quarterfinal"), ("round of 16", rf"reach the 20\d\d {c} round of 16"))],
    *[("nba", s, rf"^(.+?) {p}$") for s, p in (("champion", r"win the 2027 nba finals"), ("final", r"be the 2027 nba (?:eastern|western) conference champion"),
        ("semifinal", r"advance to the (?:eastern|western) conference finals in the 2027 nba playoffs"), ("quarterfinal", r"advance to the (?:eastern|western) conference semifinals in the 2027 nba playoffs"),
        ("playoffs", r"make the 2027 nba playoffs"), ("seed", r"finish as the #1 seed in the 2026-27 nba (?:eastern|western) conference"))],
    *[("nhl", s, rf"^(.+?) {p}$") for s, p in (("champion", r"be named the 2026-27 nhl stanley cup champion"), ("final", r"be the 2027 nhl (?:eastern|western) conference champion"),
        ("semifinal", r"advance to the (?:eastern|western) conference finals of the 2027 stanley cup playoffs"), ("quarterfinal", r"advance to the second round of the 2027 stanley cup playoffs"),
        ("playoffs", r"make the 2026-27 nhl playoffs"))],
    *[("nfl", s, rf"^(.+?) {p}$") for s, p in (("champion", r"win the 2027 nfl league championship"), ("final", r"win the 2027 nfl [an]fc championship"),
        ("semifinal", r"advance to the [an]fc championship game in the 2027 nfl playoffs"), ("quarterfinal", r"advance to the divisional round in the 2027 nfl playoffs"), ("playoffs", r"make the 2027 nfl playoffs"))],
    *[("mlb", s, rf"^(.+?) {p}$") for s, p in (("champion", r"win the 2027 world series"), ("final", r"advance to the world series in the 2027 mlb playoffs"))],
    *[("wnba", s, rf"^(.+?) {p}$") for s, p in (("champion", r"win the 2027 wnba finals"), ("final", r"advance to the finals in the 2027 wnba playoffs"))],
    *[("cfp", s, rf"^(.+?) {p}$") for s, p in (("champion", r"win the 2027 cfp national championship"), ("final", r"make the 2027 college football playoff national championship game"),
        ("semifinal", r"make college football playoff semifinals"))],
    *[("ncaa men", s, rf"^(.+?) {p}$") for s, p in (("champion", r"win the 2027 ncaa men's basketball national championship"), ("semifinal", r"reach the 2027 ncaa men's basketball final four"))],
    *[("ppa", s, rf"^(.+?) {p}$") for s, p in (("final", r"reach the final of the 2027 ppa tour finals"), ("semifinal", r"reach the semifinals of the 2027 ppa tour finals"))],
    *[(c, s, rf"^(.+?) {p}$") for c, a in (("epl", r"(?:english )?premier league"), ("laliga", r"laliga"), ("serie a", r"serie a"), ("bundesliga", r"bundesliga"), ("ligue 1", r"ligue 1")) for s, p in (
        ("champion", rf"(?:win|be) the 2026-27 {a}(?: \(epl\))? champion(?:ship)?"), ("third", rf"finish 3rd in the 2026-27 {a}"), *[(f"top {n}", rf"finish in the top {n} of the 2026-27 {a} season") for n in (2, 4, 5, 6, 10)])],
    *[(c, s, rf"^(.+?) {p}$") for c in ("ucl", "uel") for s, p in (("first", rf"finish first in {c} league phase"), ("top 8", rf"finish top 8 in {c} league phase"))],
]
STAGES = [(c, s, re.compile(p)) for c, s, p in STAGES]
LADDER = ["champion", "final", "semifinal", "quarterfinal", "round of 16", "playoffs"]
FORCES = {s: LADDER[i + 1:] for i, s in enumerate(LADDER)} | {"runner-up": LADDER[1:], "seed": ["playoffs"], "third": ["top 4", "top 5", "top 6", "top 10"], "first": ["top 8"]}
FORCES["champion"] = FORCES["champion"] + ["top 2", "top 4", "top 5", "top 6", "top 10"]
FORCES |= {f"top {n}": [f"top {k}" for k in (4, 5, 6, 10) if k > n] for n in (2, 4, 5, 6)}


def clean(s):
    s = (s or "").replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", s).strip()


def local(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(ET)


def year_of(month, day, end):
    """Year of a date without one: the last such date that is not after the end date of the market (one day of tolerance)."""
    e = local(end).replace(tzinfo=None) + timedelta(days=1)
    return e.year if datetime(e.year, month, min(day, 28)) + timedelta(days=max(0, day - 28)) <= e else e.year - 1


def parse_deadline(q, end):
    """(question with # for its deadline, (year, month, day) that still counts) or None."""
    q = clean(q).lower().rstrip("?").strip()
    d = DEADLINE.search(q)
    if not d or SKIP.search(q[:d.start()] + " " + q[d.end():]):
        return None
    before = d[0].startswith("before")
    if d[2]:
        day = datetime(int(d[4] or year_of(MONTHS.index(d[2]) + 1, int(d[3]), end)), MONTHS.index(d[2]) + 1, int(d[3]))
        day -= timedelta(days=before)
    elif d[5]:
        mo = MONTHS.index(d[5]) + 1
        yy = int(d[6] or year_of(mo, 1 if before else 28, end))
        day = datetime(yy, mo, 1) - timedelta(days=1) if before else datetime(yy, mo, calendar.monthrange(yy, mo)[1])
    elif d[7]:
        day = datetime(int(d[7]) - (not d[1]), 12, 31)                      # "by 2027" and "before 2027" end with 2026
    else:
        day = datetime(int(d[8]), 12, 31)
    if not (d[4] or d[6] or d[7] or d[8]) and abs((local(end).replace(tzinfo=None) - day).days) > 45:      # no year in the text and an end date that does not fit: do not guess
        return None
    return re.sub(r"\s+", " ", q[:d.start()] + "#" + q[d.end():]).strip(), (day.year, day.month, day.day)


def window(when, m):
    """(first day or None = from creation, last day, kind)"""
    w = when.lower().strip()
    d = parse_deadline("x " + w, m["end"]) if re.match(r"by|before|in 20\d\d", w) else None
    if d:
        return None, "%04d-%02d-%02d" % d[1], "to a date"
    x = re.fullmatch(rf"(?:on )?{DATE}", w)
    if x and w.startswith("on"):
        s = f"{x[3] or year_of(MONTHS.index(x[1]) + 1, int(x[2]), m['end'])}-{MONTHS.index(x[1]) + 1:02d}-{int(x[2]):02d}"
        return s, s, "day"
    x = re.fullmatch(rf"{DATE}\s*[-–]\s*(?:{MON}\s+)?(\d{{1,2}})(?:,?\s*(20\d\d))?", w)
    if x:
        m1, m2 = MONTHS.index(x[1]) + 1, MONTHS.index(x[4] or x[1]) + 1
        y2 = int(x[6] or year_of(m2, int(x[5]), m["end"]))
        return f"{y2 - (m1 > m2)}-{m1:02d}-{int(x[2]):02d}", f"{y2}-{m2:02d}-{int(x[5]):02d}", "week"
    x = re.fullmatch(rf"week of {DATE}", w)
    if x:
        a = datetime(int(x[3] or year_of(MONTHS.index(x[1]) + 1, int(x[2]), m["end"])), MONTHS.index(x[1]) + 1, int(x[2]))
        return a.strftime("%Y-%m-%d"), (a + timedelta(days=6)).strftime("%Y-%m-%d"), "week"
    x = re.fullmatch(rf"(in|end of) {MON}(?:\s+(20\d\d))?", w)
    if x:
        mo = MONTHS.index(x[2]) + 1
        yy = int(x[3] or year_of(mo, 28, m["end"]))
        last = f"{yy}-{mo:02d}-{calendar.monthrange(yy, mo)[1]:02d}"
        return (f"{yy}-{mo:02d}-01" if x[1] == "in" else last), last, "month"
    return None


def parse_price(m):
    q = clean(m["q"]).lower()
    x = PRICE.match(q)
    w = window(x["when"], m) if x else None
    if not w or " or " in x["asset"] or "first" in q or "between" in q:
        return None
    side, verb, d = x["side1"] or x["side2"] or "", x["verb"], clean(m["desc"]).lower()
    up = True if "high" in side or verb == "reach" or "above" in verb else False if "low" in side or "dip" in verb or "below" in verb else None
    if up is None:
        g, l = bool(re.search(r"greater|higher|above", d)), bool(re.search(r"lower|less than|below", d))
        if g == l:
            return None
        up = g
    close = "above" in verb or "below" in verb
    if close and w[0] is None:
        return None
    return dict(asset=x["asset"], up=up, level=float(x["num"].replace(",", "")) * UNIT.get(x["unit"] or "", 1.0), stated=w[0], to=w[1], kind=w[2], close=close,
                **{"from": w[0] or m["created"]}, late=max(filter(None, (w[0], m["created"] if w[0] is None or re.search("after market creation|creation of this market", d) else None))))


def plain(desc, numbers=True):
    s = clean(desc).lower()
    s = re.sub(rf"{DATE}|{MON}\s+20\d\d|\b20\d\d(?:-\d\d)?\b|{MON}\b", "DATE", s)
    if not numbers:
        s = re.sub(r"\$?\d[\d,]*(?:\.\d+)?\s?(?:k|m|b|t|%|million|billion|trillion)?\b\+?", "N", s)
    return re.sub(r"\s+", " ", s)


def sentences(s):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Za-z\"(])", s) if x.strip()]


def only_in(a, b, numbers=True):
    other = {plain(x, numbers) for x in sentences(clean(b))}
    return [x for x in sentences(clean(a)) if plain(x, numbers) not in other]


def cutoff(desc):
    x = re.search(rf"(?:postponed|delayed|not (?:been )?(?:completed|declared)|within that|no .{{0,40}}declared)[^.]*?(?:after|beyond|by|before)\s+{DATE}", clean(desc).lower())
    return (int(x[3] or 0), MONTHS.index(x[1]) + 1, int(x[2])) if x else None


def binance(m):
    d = clean(m["desc"]).lower()
    return bool(re.search(r"binance 1[- ]minute candle", d)) and "binance.com" in (m["src"] or d) and bool(re.search(r"\bet\b", d))


def label(kind, a, b, x=None, y=None):
    """SAFE / UNSURE / REJECT and the reasons."""
    why, da, db = [], a["desc"], b["desc"]
    numbers = kind == "deadline"
    same = plain(da, numbers) == plain(db, numbers)
    like = difflib.SequenceMatcher(None, plain(da, numbers).split(), plain(db, numbers).split(), autojunk=False).ratio()
    if HALF.search(da) or HALF.search(db):
        why.append("a 50/50 result is possible in the rules")
    if kind == "price":
        if y["late"] > x["from"]:
            why.append("B may not count prices from before it was created, and it was created after the window of A began")
        if not (binance(a) and binance(b) and a["src"] == b["src"]) and not (same and not x["close"] and not y["close"]):
            why.append("price source or wording differs")
            if a["src"] != b["src"] and like < .5:
                return "REJECT", why + ["different price sources and texts"]
    elif kind == "stage":
        ca, cb = cutoff(da), cutoff(db)
        if cb and (not ca or cb < ca):
            why.append(f"B turns to No if the competition is postponed past {cb[0]}-{cb[1]:02d}-{cb[2]:02d}, A " + (f"only past {ca[0]}-{ca[1]:02d}-{ca[2]:02d}" if ca else "names no such date"))
        if cb is None and re.search("postponed|cancel", clean(db).lower()) and "no" in clean(db).lower() and ca is None:
            why.append("postponement clause without a date I could read")
    else:
        if (a["src"] or "") != (b["src"] or "") and a["src"] and b["src"]:
            why.append("different resolution source")
        if CREATED.search(db) and b["created"] > a["created"]:
            why.append("B counts only events after its own creation, and A was created earlier")
        if not same:
            why.append("wording differs")
            if like < .5:
                return "REJECT", why + [f"only {like:.0%} of the words match"]
    return ("UNSURE" if why else "SAFE"), why


def find_pairs(ms):
    out = {}

    def add(kind, a, b, x=None, y=None):
        if a["event"] != b["event"] and (a["id"], b["id"]) not in out:
            lab, why = label(kind, a, b, x, y)
            out[a["id"], b["id"]] = dict(a=a, b=b, kind=kind, label=lab, notes=why)

    prices, dates, teams, numbers = defaultdict(list), defaultdict(list), defaultdict(dict), defaultdict(list)
    for m in ms:
        p = parse_price(m)
        if p:
            prices[p["asset"], p["up"]].append((p, m))
            continue
        d = parse_deadline(m["q"], m["end"])
        if d:
            dates[d[0]].append((d[1], m))
        q = clean(m["q"]).lower().rstrip("?")
        if m["sport"]:
            t = re.sub(r"^will (the )?", "", q)
            for c, s, rx in STAGES:
                h = rx.match(t)
                if h and not re.search(r"division|conference$|\bteam$", h[1]):
                    teams[c, h[1]].setdefault(s, m)
        n = list(re.finditer(r"\btop[- ](\d+)\b|\b(\d[\d,]*(?:\.\d+)?)\+", q))
        if len(n) == 1:
            k = n[0]
            numbers[q[:k.start()] + ("top #" if k[1] else "#+") + q[k.end():], m["end"][:10]].append((-float(k[1]) if k[1] else float(k[2].replace(",", "")), m))
    for L in prices.values():
        for x, a in L:
            best = {}
            for y, b in L:
                if y["close"] or a["event"] == b["event"] or y["to"] < x["to"] or (y["stated"] and (x["stated"] is None or y["stated"] > x["stated"])):
                    continue
                if (x["stated"], x["to"], x["level"], x["close"]) == (y["stated"], y["to"], y["level"], y["close"]) and a["id"] > b["id"]:
                    continue
                gap = (x["level"] - y["level"]) * (1 if x["up"] else -1)
                if gap >= 0 and (b["event"] not in best or gap < best[b["event"]][0]):
                    best[b["event"]] = (gap, y, b)
            for _, y, b in best.values():
                add("price", a, b, x, y)
    for L in dates.values():
        for d, a in L:
            best = {}
            for e, b in L:
                if e > d and a["event"] != b["event"] and (b["event"] not in best or e < best[b["event"]][0]):
                    best[b["event"]] = (e, b)
            for _, b in best.values():
                add("deadline", a, b)
    for T in teams.values():
        for s, a in T.items():
            b = next((T[k] for k in FORCES.get(s, []) if k in T and T[k]["event"] != a["event"]), None)
            if b:
                add("stage", a, b)
    for L in numbers.values():
        for v, a in L:
            easier = [(v - w, b) for w, b in L if w < v and b["event"] != a["event"]]
            if easier:
                add("level", a, min(easier, key=lambda z: z[0])[1])
    return list(out.values())


def read_events(lines):
    """Open Yes/No markets of a list of events, in the form the finder needs."""
    now = datetime.now(timezone.utc)
    for e in lines:
        tags = {t.get("label") for t in e.get("tags") or []}
        for m in e.get("markets") or []:
            if m.get("closed") or not m.get("acceptingOrders") or m.get("outcomes") != '["Yes", "No"]' or not m.get("endDate"):
                continue
            if local(m["endDate"]) < now - timedelta(days=14):
                continue
            tok = json.loads(m["clobTokenIds"])
            f = (m.get("feeSchedule") or {}) if m.get("feesEnabled", True) else {}
            yield dict(id=str(m["id"]), event=str(e["id"]), title=clean(e["title"]), slug=e.get("slug"), q=clean(m["question"]), desc=m.get("description") or "", end=m["endDate"],
                       start=m.get("startDate") or m["createdAt"], created=m["createdAt"], src=m.get("resolutionSource") or "", sport=bool(tags & {"Sports", "Esports"}), cond=m["conditionId"],
                       yes=tok[0], no=tok[1], rate=float(f.get("rate") or 0), exponent=f.get("exponent"), bid=float(m.get("bestBid") or 0), ask=float(m.get("bestAsk") or 1), min=float(m.get("orderMinSize") or 5))


def why_text(p):
    return WORDS[p["kind"]] + (" The noon or closing price of A is itself a price inside the window of B." if re.search(r"\b(be|close) (above|below)\b", p["a"]["q"]) and p["kind"] == "price" else "")


def family(p):
    """Pairs with the same rule texts (other names, dates, numbers and coins) are one thing to check."""
    coin = r"\b(bitcoin|ethereum|solana|xrp|ripple|dogecoin|bnb|hyperliquid|btc|eth|sol|doge|hype)\b"
    return (p["kind"], tuple(re.sub(r"\d[\d-]*", "N", n) for n in p["notes"]), *(re.sub(coin, "COIN", plain(p[s]["desc"], False)) for s in "ab"))


def write_md(pairs, path):
    n = Counter((p["label"], p["kind"]) for p in pairs)
    with open(path, "w", encoding="utf8") as f:
        f.write(f"# Linked pairs, {datetime.now(timezone.utc):%d %B %Y %H:%M} UTC\n\nTrade that would use a gap: YES on B plus NO on A. SAFE comes from a text check by a program; please check by hand.\n"
                "Pairs with the same rule texts stand together: read the rules once, then look over the list of pairs.\n\n")
        f.write("| | deadline | level | price | stage |\n|---|---|---|---|---|\n" + "".join(f"| {l} | " + " | ".join(str(n[l, k]) for k in ("deadline", "level", "price", "stage")) + " |\n" for l in ("SAFE", "UNSURE", "REJECT")))
        for l in ("SAFE", "UNSURE", "REJECT"):
            groups = defaultdict(list)
            for p in pairs:
                if p["label"] == l:
                    groups[family(p)].append(p)
            f.write(f"\n## {l}: {len(groups)} different rule texts\n")
            for i, g in enumerate(sorted(groups.values(), key=lambda g: (g[0]["kind"], -len(g))), 1):
                p, a, b = g[0], g[0]["a"], g[0]["b"]
                f.write(f"\n### {l} {i} ({p['kind']}, {len(g)} pairs)\n- **Why A forces B:** {why_text(p)}\n- **Doubts:** {'; '.join(p['notes']) or 'none found'}\n")
                if l != "REJECT":
                    num = p["kind"] == "deadline"
                    f.write(f"- **Source A / B:** {a['src'] or 'in the text'} / {b['src'] or 'in the text'}\n- **Only in the rules of A:** {' / '.join(only_in(a['desc'], b['desc'], num)) or 'nothing'}\n"
                            f"- **Only in the rules of B:** {' / '.join(only_in(b['desc'], a['desc'], num)) or 'nothing'}\n- **Full rule A:** {clean(a['desc'])}\n- **Full rule B:** {clean(b['desc'])}\n")
                f.write("- **Pairs (A, then B):**\n" + "".join(f"  - {x['a']['q']} (ends {x['a']['end'][:10]}, event {x['a']['slug']}) | {x['b']['q']} (ends {x['b']['end'][:10]}, event {x['b']['slug']})\n" for x in g))


if __name__ == "__main__":
    with gzip.open(ROOT / "data" / "open_events.jsonl.gz", "rt", encoding="utf8") as f:
        ms = list(read_events(json.loads(l) for l in f))
    P = find_pairs(ms)
    with open(ROOT / "data" / "pairs.jsonl", "w", encoding="utf8") as f:
        f.writelines(json.dumps(p) + "\n" for p in P)
    write_md(P, ROOT / "gaps" / "B2_pairs.md")
    print("markets", len(ms), "pairs", len(P), "markets in pairs", len({m for p in P for m in (p["a"]["id"], p["b"]["id"])}))
    for k, v in sorted(Counter((p["label"], p["kind"]) for p in P).items()):
        print("  ", *k, v)
