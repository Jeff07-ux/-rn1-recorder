import json, sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cheap_report as C

D = 86400


def buy(i, acc="Main", day=0, side=0, price=.5, shares=20, kind="main", ex="smart", cid="c", t=None):
    return dict(event="buy", account=acc, bet=i, cid=cid, side=side, kind=kind, exit=ex, t=day * D if t is None else t, shares=shares, price=price, usd=shares * price, fee=.05, reaction=.4)


def out(i, pl, shares=20, how="sell", t=0): return dict(event=how, bet=i, account="Main", pl=pl, shares=shares, t=t)


def test_only_finished_bets_count():
    f = C.finished([buy("a"), out("a", 1., 8), out("a", 1., 12), buy("b"), out("b", 5., 10), buy("c"), out("c", -2., how="end")])
    assert {x["bet"]: x["c"] for x in f} == {"a": pytest.approx(10), "c": pytest.approx(-10)}


def test_against_random_uses_same_side_and_band():
    r = C.finished([buy("r1", price=.5), out("r1", .2), buy("r2", price=.5), out("r2", .6), buy("r3", price=.9), out("r3", 9.), buy("r4", side=1), out("r4", 9.)])
    b = C.finished([buy("a", price=.45), out("a", 1.), buy("z", price=.1), out("z", 50.)])
    m, q, n = C.against_random(b, r)
    assert m == pytest.approx(5 - 2) and q is None and n == 1                # 5c against (1c + 3c) / 2; no random buy at 10c


def test_range_covers_a_real_gain_and_not_zero():
    g = np.random.default_rng(0); L = []; R = []
    for d in range(40):
        for k in range(6):
            L += [buy(f"b{d}{k}x", day=d), out(f"b{d}{k}x", 20 * (.05 + .03 * g.standard_normal()))]
            R += [buy(f"r{d}{k}x", day=d), out(f"r{d}{k}x", 20 * (.01 + .03 * g.standard_normal()))]
    m, (lo, hi), n = C.against_random(C.finished(L), C.finished(R))
    assert n == 240 and 0 < lo < 4 < hi < 6 and lo < m < hi


def test_same_buys():
    a = C.finished([buy("m1", t=5), out("m1", 2.), buy("m2", t=9), out("m2", 2.)]); b = C.finished([buy("c1", t=5), out("c1", 1.)])
    assert C.same_buys(a, b) == [(0, pytest.approx(5))]


def test_worst_fall():
    assert C.fall([1100, 990, 1200, 1080]) == pytest.approx(-10) and C.fall([]) == 0 and C.fall([900]) == pytest.approx(-10)


def test_empty_folder(tmp_path):
    s = C.scorecard(tmp_path)
    assert "| Main | $1000 |" in s and "none yet" in s


def test_price_table_signs(tmp_path):
    rows = [dict(what="buy", side=0, price=.40, mid0=.39, mid60=.41, real=.395), dict(what="buy", side=1, price=.40, mid0=.61, mid60=.60, real=None),
            dict(what="sell", side=1, price=.30, mid0=.68, mid60=.70, real=.31)]
    (tmp_path / "checks.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + '\n{"half')
    s = C.scorecard(tmp_path)
    assert "| buy | 2 | +1.0 | 1 | +0.5 | +1.5 |" in s and "| sell | 1 | +2.0 | 1 | +1.0 | -2.0 |" in s


def test_real_bot_files(tmp_path):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from test_paper_cheap import cheap, go, make
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); go(bot, clock, 1200); web.shift = {}; go(bot, clock, 25 * 3600, 900)
    s = C.scorecard(bot.out)
    assert "| Control | $10" in s and "too few days" in s and "| buy | " in s
