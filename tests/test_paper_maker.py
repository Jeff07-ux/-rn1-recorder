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


def limited(delta, trades, value=.30, pos=None, **kw):
    t = np.arange(T0 - 10, T0 + 300, 5.0)
    b = dict(bt=t, bb=np.full(len(t), .29), ba=np.full(len(t), .31), tr=list(trades), lv={})
    st = {"cash": 500.0, "pos": pos or {}}
    v = value if isinstance(value, np.ndarray) else np.full(len(G), value)
    risk = {"rest": {}, "coin": {"a": "bitcoin"}, "delta": {"a": [delta] * len(G)}, "value": {"a": v.tolist()}}
    return K.simulate(M, {"a": b}, {"a": np.full(len(G), .30)}, G, st, dict(K.BASE, skew=0.0, dir_cap=300.0, day_stop=15.0, **kw), {}, risk), st


def test_exposure_cap_shrinks_orders_and_allows_only_reducing_ones():
    assert K.fit(20, 10, 0, 0, 300) == 20 and K.fit(20, 30, 0, 0, 300) == 10 and K.fit(20, 30, 0, 200, 300) == 0
    assert K.fit(20, -10, 280, 0, 300) == 20 and K.fit(20, 10, 280, 0, 300) == 0 and K.fit(20, -30, -200, 0, 300) == 0
    sells = [(T0 + 20 + 10 * i, True, .28, 100.0) for i in range(8)]
    fl, st = limited(30.0, sells)
    assert sum(x[4] for x in fl) == 10 and st["pos"]["a"][0] * 30 <= 300
    assert sum(x[4] for x in limited(1.0, sells)[0]) == 60                       # far below the cap: only the share limit counts
    fl, _ = limited(30.0, [(T0 + 20, False, .32, 100.0)], pos={"a": [40.0, 0.0, 12.0]})
    assert [(x[1], x[4]) for x in fl] == [(1, 20.0)]                              # above the cap: selling is still allowed


def test_day_stop_cancels_everything_until_the_next_day():
    v = np.where(G < T0 + 50, .60, .30)                                           # 60 shares lose $18
    late = [(T0 + 100, False, .32, 100.0), (T0 + 100, True, .28, 100.0)]
    fl, st = limited(1.0, late, value=v, pos={"a": [60.0, 0.0, 36.0]})
    assert fl == [] and st["day"][2]
    assert limited(1.0, late, value=np.full(len(G), .60), pos={"a": [60.0, 0.0, 36.0]})[0]
    st2 = {"cash": 500.0, "pos": {}, "day": [int(T0 // 86400) - 1, 900.0, True]}
    risk = {"rest": {}, "coin": {"a": "bitcoin"}, "delta": {"a": [1.0] * len(G)}, "value": {"a": [.3] * len(G)}}
    K.simulate(M, {"a": dict(bt=np.array([T0 - 10]), bb=np.array([.29]), ba=np.array([.31]), tr=[], lv={})}, {"a": np.full(len(G), .30)}, G, st2, dict(K.BASE, dir_cap=300.0, day_stop=15.0), {}, risk)
    assert st2["day"] == [int(T0 // 86400), 500.0, False]


def test_delta_matches_a_small_move_and_direction_explains_it():
    m = dict(level=50_000.0, side="high", coin="bitcoin")
    price = lambda s: 2 * K.P.NormalDist().cdf(-60 * np.log(50_000 / s))
    s = 49_000.0
    d = K.deltas(m, np.array([price(s)]), np.array([s]))[0]
    assert abs(d - (price(s * 1.0001) - price(s * .9999)) / .0002) < .02 * d and K.deltas(dict(m, side="low", level=48_000.0), np.array([.3]), np.array([s]))[0] < 0
    path = np.linspace(49_000, 49_300, len(G))
    V = {"a": np.array([price(x) for x in path])}
    spot = {"bitcoin": (G, path)}
    moved, top = K.direction({"spot": spot}, {"a": m}, V, G, .5, {"a": 50.0}, [], {}, (np.array([0.0]), np.array([np.nan])))
    assert abs(moved - 50 * (V["a"][390] - V["a"][0])) < .05 * moved and top > 50 * d


def test_new_accounts_wait_for_their_first_hour():
    assert set(K.ACCOUNTS) == {"main", "slow_5s", "edge_1c", "day_week", "safe_fast", "safe_now"}
    assert all("dir_cap" not in K.ACCOUNTS[n] and "step" not in K.ACCOUNTS[n] for n in ("main", "slow_5s", "edge_1c", "day_week"))
    assert K.ACCOUNTS["safe_fast"]["start"] > K.START


def test_only_accounts_that_have_started_are_run(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(K, "results", lambda http, slugs: {})
    monkeypatch.setattr(K, "play", lambda p, prm, *a: seen.append(prm) or None)
    monkeypatch.setattr(K, "report", lambda d: None)
    part = lambda key: dict(key=key, ms=[], books={}, spot={}, span=(0, 0))
    K.run_hour([part("2026122213") | dict(ms=[dict(condition_id="a", coin="bitcoin", event_slug="e")])], tmp_path, None)
    assert seen == [K.ACCOUNTS[n] for n in ("main", "slow_5s", "edge_1c", "day_week")]
    seen.clear()
    K.run_hour([part("2026122214") | dict(ms=[dict(condition_id="a", coin="bitcoin", event_slug="e")])], tmp_path, None)
    assert len(seen) == 6


def test_the_accounts_do_not_trade_solana(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(K, "results", lambda http, slugs: seen.append(set(slugs)) or {})
    monkeypatch.setattr(K, "play", lambda d, *a, **k: seen.append([m["coin"] for m in d["ms"]]))
    ms = [dict(condition_id=c, coin=c, event_slug=c) for c in ("bitcoin", "ethereum", "solana")]
    try:
        K.run_hour([dict(key="2026122220", ms=ms, books={}, spot={}, span=(0, 1))], tmp_path, None)
    except Exception:                                      # nothing was played, so there may be nothing to report
        pass
    assert seen[0] == {"bitcoin", "ethereum"} and len(seen) > 1 and all(x == ["bitcoin", "ethereum"] for x in seen[1:])
