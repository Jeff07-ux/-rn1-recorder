"""Quote, cancel, queue and cash rules of paper_maker.simulate."""
import sys
from pathlib import Path

import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import paper_maker as K

T0 = 1_000_000.0
G = T0 + .5 * np.arange(400)
M = [dict(condition_id="a", tick=.01)]


def go(trades=(), fair=.30, bb=.29, ba=.31, lv=None, cash=500.0, pos=None, res=None, **kw):
    t = np.arange(T0 - 10, T0 + 300, 5.0)
    b = dict(bt=t, bb=np.full(len(t), bb), ba=np.full(len(t), ba), tr=list(trades), lv={k: (np.array([T0 - 10]), np.array([float(v)])) for k, v in (lv or {}).items()})
    st = {"cash": cash, "pos": pos or {}}
    f = fair if isinstance(fair, np.ndarray) else np.full(len(G), fair)
    return K.simulate(M, {"a": b}, {"a": f}, G, st, dict(K.BASE, **kw), res or {}), st


def test_joins_the_best_bid_and_waits_behind_the_queue():
    fl, _ = go([(T0 + 50, True, .29, 100.0), (T0 + 60, True, .29, 15.0)], lv={(0, .29): 100})
    assert [(x[1], x[3], x[4]) for x in fl] == [(0, .29, 15.0)]


def test_never_quotes_closer_than_edge_to_the_fair_price():
    fl, _ = go([(T0 + 50, True, .29, 50.0)], fair=.291)
    assert fl == []                                       # .29 is only 0.1c below fair: we stand at .28
    fl, _ = go([(T0 + 50, True, .28, 50.0)], fair=.291)
    assert fl[0][3] == .28


def test_cancel_lands_after_the_delay_only():
    f = np.where(G < T0 + 50, .30, .28)
    assert len(go([(T0 + 50.3, True, .29, 50.0)], fair=f)[0]) == 1      # still exposed
    assert len(go([(T0 + 50.7, True, .29, 50.0)], fair=f)[0]) == 0


def test_position_cap_and_pairs_pay_one_dollar():
    fl, st = go([(T0 + 5 + 5 * i, True, .28, 100.0) for i in range(10)], skew=0.0)
    assert sum(x[4] for x in fl) == 60 and st["pos"]["a"][0] == 60
    fl, st = go([(T0 + 50, True, .28, 20.0), (T0 + 60, False, .32, 20.0)], skew=0.0)
    assert abs(st["cash"] - 500 - 20 * .02) < 1e-9 and st["pos"]["a"][:2] == [0, 0]


def test_cash_limit_and_settlement():
    fl, st = go([(T0 + 50, True, .28, 20.0)], cash=3.0)
    assert fl == [] and st["cash"] == 3.0                 # 20 shares at 29c do not fit
    _, st = go(cash=0.0, pos={"a": [10.0, 0.0, 3.0]}, res={"a": (1.0, T0 + 20)}, fair=np.full(len(G), np.nan))
    assert st["cash"] == 10.0 and not st["pos"]


def test_hours_continue_from_the_saved_state_and_settle(tmp_path, monkeypatch):
    def part(key, t0, bid, trades):
        t = np.arange(t0 - 10, t0 + 700, 5.0)
        b = dict(bt=t, bb=np.full(len(t), bid), ba=np.full(len(t), bid + .02), tr=trades, lv={}, known=t0 - 10)
        m = dict(condition_id="a", tick=.01, kind="day", coin="bitcoin", side="high", level=50_000.0, end_ts=T0 + 1e6, event_slug="e")
        return dict(key=key, ms=[m], books={"a": b}, spot={"bitcoin": (t, np.full(len(t), 44_000.0))}, span=(t0 - 10, t0 + 690))
    won = {}
    monkeypatch.setattr(K, "results", lambda http, slugs: dict(won) if slugs == {"e"} else {})
    K.run_hour([part("2026122213", T0, .29, [(T0 + 400, True, .28, 20.0)])], tmp_path, None)
    s = K.json.loads((tmp_path / K.NAME / "state.json").read_text())
    assert s["hour"] == "2026122213" and s["acc"]["main"]["pos"]["a"][0] == 20 and abs(s["acc"]["main"]["cash"] - (500 - 20 * .29)) < 1e-9
    won["a"] = (1.0, T0 + 3700)
    K.run_hour([part("2026122214", T0 + 3600, .29, [])], tmp_path, None)
    s = K.json.loads((tmp_path / K.NAME / "state.json").read_text())
    assert not s["acc"]["main"]["pos"] and abs(s["acc"]["main"]["cash"] - (500 + 20 * .71)) < 1e-9
    card = (tmp_path / K.NAME / "SCORECARD.md").read_text()
    assert "| main | 0.4 | 1 |" in card and "+14.20" in card
