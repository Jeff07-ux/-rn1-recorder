"""Settlement of Polymarket daily highest temperature events by the rules in force since 23 October 2026 (saved in data/rules).

Routine reports only (the caller leaves SPECI out). Temperatures are whole tenths of a degree Celsius, so every rounding is exact.
"""
import re
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

RULE_MARK = 'highest temperature reported in the hourly temperature remark of any routine (METAR) observation'
FIRST_DAY = '2026-10-23'
_T = re.compile(r'(?:^|\s)T([01])(\d{3})[01]\d{3}(?=\s|$|=)')
_BODY = re.compile(r'(?:^|\s)(M?)(\d{2})/(?:M?\d{2}|//)?(?=\s|$|=)')


def tenths(report: str) -> int | None:
    """Temperature in tenths of a degree Celsius: the T group of the remarks, else the body, else None."""
    body, mark, remarks = report.partition(' RMK')
    t = _T.search(remarks) if mark else None
    if t:
        return -int(t[2]) if t[1] == '1' else int(t[2])
    b = _BODY.search(body)
    return None if not b else (-10 if b[1] else 10) * int(b[2])


def fahrenheit(c10: int) -> int:
    """Whole degrees Fahrenheit, rounded once, halves up. In fiftieths of a degree: F x 50 = c10 x 9 + 1600."""
    return (c10 * 9 + 1600 + 25) // 50


def bracket(question: str) -> tuple[int | None, int | None]:
    """Lowest and highest whole degree of a market, both included. None = open end."""
    q = question.replace('–', '-').replace('−', '-')
    m = re.search(r'be between (-?\d+)(?:°F)?(?:-| and )(-?\d+)°F on', q)
    if m:
        return int(m[1]), int(m[2])
    m = re.search(r'be (-?\d+)°F or (below|higher) on', q)
    if m:
        return (None, int(m[1])) if m[2] == 'below' else (int(m[1]), None)
    raise ValueError(f'unknown range: {question}')


def check_brackets(bs: list) -> None:
    """The ranges of an event must cover every whole degree exactly once."""
    s = sorted(bs, key=lambda b: -10 ** 6 if b[0] is None else b[0])
    if s[0][0] is not None or s[-1][1] is not None or any(a[1] is None or b[0] != a[1] + 1 for a, b in zip(s, s[1:])):
        raise ValueError(f'ranges do not fit together: {s}')


def inside(f: int, b: tuple) -> bool:
    return (b[0] is None or f >= b[0]) and (b[1] is None or f <= b[1])


def day(zone: str, d: str) -> tuple[float, float]:
    """Start and end (unix seconds) of a calendar day on the station's local clock."""
    a = datetime.strptime(d, '%Y-%m-%d')
    return tuple(x.replace(tzinfo=ZoneInfo(zone)).timestamp() for x in (a, a + timedelta(days=1)))


def high(reports: list, zone: str, d: str) -> tuple[int | None, int]:
    """reports: (unix time, text) in the order received. Highest value of the local day in tenths, and the number of reports with a temperature.
    A later version of the same report time replaces the earlier one."""
    a, b = day(zone, d)
    v = [x for x in (tenths(r) for r in {t: r for t, r in reports if a <= t < b}.values()) if x is not None]
    return (max(v) if v else None), len(v)


def require_current_rules(d: str, rules: str) -> None:
    if d < FIRST_DAY or RULE_MARK not in rules:
        raise ValueError(f'{d}: not under the rules this module knows')
