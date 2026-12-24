import json, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sets_rule as R

DAY = json.loads((Path(__file__).parent / "sets_day.json").read_text())


def day_markets(d=DAY):
    out = []
    for m in d["markets"]:
        k, lo, hi = R.bounds(m["question"])
        out.append(dict(id=m["id"], toks=[m["id"] + "y", m["id"] + "n"], coin=d["coin"], kind=k, lo=lo, hi=hi, end=d["end"], rate=.01, question=m["question"]))
    return out


def test_questions():
    f = R.bounds
    assert f("Will the price of Bitcoin be above $44,000 on December 24?") == ("above", 44000, None)
    assert f("Will the price of Bitcoin be between $40,000 and $42,000 on December 24?") == ("range", 40000, 42000)
    assert f("Will the price of Bitcoin be less than $36,000 on December 24?") == ("range", None, 36000)
    assert f("Will the price of Bitcoin be greater than $54,000 on December 24?") == ("range", 54000, None)
    assert f("Will the price of Ethereum be $2,800 or higher on December 24?") == ("range", 2800, None)
    assert f("Bitcoin Up or Down on December 24?") is None


def test_every_set_pays_exactly_its_amount():
    sets, M = R.build(day_markets()), {m["id"]: m for m in day_markets()}
    assert len(sets) >= 12 and {len(s["legs"]) for s in sets} == {2, 3}

    def yes(m, close):                                       # Polymarket's rules: above = higher than, a range includes its lower border
        return close > m["lo"] if m["kind"] == "above" else (m["lo"] is None or close >= m["lo"]) and (m["hi"] is None or close < m["hi"])
    K = sorted({m["lo"] for m in M.values() if m["kind"] == "above"})
    for close in [K[0] - 50] + [k + .01 for k in K] + [k + 30 for k in K]:
        for s in sets:
            assert sum(yes(M[i], close) == (y == 0) for i, y in s["legs"]) == s["pay"], (close, s)
    assert sum(yes(M[i], K[2]) == (y == 0) for i, y in next(s for s in sets if s["hi"] == K[2] and s["y"] == 0)["legs"]) == 0        # border to the cent: the known exception


def test_real_results_pay_the_amount():
    res = {m["id"]: m["yes"] for m in DAY["markets"]}
    for s in R.build(day_markets()):
        assert sum(res[i] if y == 0 else 1 - res[i] for i, y in s["legs"]) == s["pay"]


def test_fee_and_trade_side():
    assert R.fee(.5, .01) == pytest.approx(.0025) and R.fee(.5, 0) == 0
    assert R.side(0, "BUY", .3) == (0, .3)
    assert R.side(1, "BUY", .3) == (1, .3)
    assert R.side(0, "SELL", .3) == (1, pytest.approx(.7))
    assert R.side(1, "SELL", .3) == (0, pytest.approx(.7))


def filled_vol(until=9e18):
    v, M, i = R.Vol(), {m["id"]: m for m in day_markets()}, 0
    for t, y, p, n, k in sorted((t, y, p, n, m["id"]) for m in DAY["markets"] for t, y, p, n in m["trades"]):
        if M[k]["kind"] != "above" or t > until:
            continue
        while i + 1 < len(DAY["spot"]) and DAY["spot"][i + 1][0] <= t:
            i += 1
        v.add(t, p if y == 0 else 1 - p, M[k]["lo"], DAY["spot"][i][1] if DAY["spot"][i][0] <= t else None, DAY["end"])
    return v


def test_volatility_and_fair_price_equal_the_replay():
    v, sets = filled_vol(), {(s["lo"], s["hi"]): s for s in R.build(day_markets()) if s["y"] == 0}
    assert len(DAY["fair"]) > 20
    for t, lo, hi, S, vol, want in DAY["fair"]:
        assert v.at(t) == pytest.approx(vol, rel=1e-5)          # the saved prices have 6 decimals
        got = R.fair(sets[lo, hi], S, v.at(t), t)
        assert got == pytest.approx(want, abs=1e-5)
        assert sum(got) == pytest.approx(sets[lo, hi]["pay"])


def test_volatility_uses_only_the_past_and_trim_changes_nothing():
    t = DAY["fair"][len(DAY["fair"]) // 2][0]
    full, past = filled_vol(), filled_vol(until=t)
    assert full.at(t) == past.at(t)
    past.trim(t)
    assert full.at(t) == past.at(t)


def test_no_fair_price_without_inputs():
    s = R.build(day_markets())[0]
    assert R.fair(s, None, .005, s["end"] - 3600) is None
    assert R.fair(s, 2000, None, s["end"] - 3600) is None
    assert R.fair(s, 2000, .005, s["end"]) is None
    assert R.Vol().at(0) is None


def test_no_set_when_a_border_is_missing():
    M = day_markets()
    k = [m for m in M if m["kind"] == "above"][3]
    assert len(R.build([m for m in M if m is not k])) < len(R.build(M))
