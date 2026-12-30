"""Tests of the danger-score backtest. Run: RN1_ROOT=<replay code> python -m pytest test_danger.py"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
sys.path[:0] = [os.environ["RN1_ROOT"], str(Path(__file__).parent)]
import danger as D
from rn1bot.mmsim import Params, MakerEngine

T0 = 1_766_400_000_000
META = {"tokens": ["A", "B"], "question": "Will it?", "event_slug": "e", "tick": 0.01, "rate_per_day": 1440.0, "rewards_max_spread": 4.5, "rewards_min_size": 50, "end_date": "2027-06-01T00:00:00Z"}
PRM = Params(size=100, ticks_back=0, latency_ms=300, rewards=True, rebate_bps=0, inv_cap=300)
SNAP = [(T0, 1, 0, .50, 500.), (T0, 1, 0, .49, 500.), (T0, 1, 1, .52, 500.), (T0, 1, 1, .53, 500.)]


def run(events, make):
    """events: (t, kind, side, price, size); every print is also known to the queue model"""
    prints = {"A": {}}
    for t, k, s, p, z in events:
        if k == 2: prints["A"].setdefault(p, []).append([t, z])
    e = make({"A": META}, prints)
    for t, k, s, p, z in events: e.on_event("A", t, k, s, p, z, 0)
    return e


def quiet(t0, t1, step=200):
    """far-away level changes: they only move the clock"""
    return [(t, 0, 0, .40, 10. + (t // step) % 2) for t in range(t0, t1, step)]


def sell(t, left):
    """sellers take the bid level at .50 down to `left` shares (500 before)"""
    return [(t, 0, 0, .50, left), (t, 2, 1, .50, 500. - left + 100.)]


class Always:
    """a score that is dangerous between a and b"""
    def __init__(self, a, b): self.a, self.b = a, b
    def danger(self, x, size, t): return 1e9 if self.a <= t < self.b else -1.0


def test_collecting_changes_nothing_in_the_replay():
    ev = SNAP + quiet(T0 + 200, T0 + 100_000) + sell(T0 + 100_000, 0.) + quiet(T0 + 100_200, T0 + 200_000)
    a = run(ev, lambda f, p: MakerEngine(PRM, f, prints=p)); b = run(ev, lambda f, p: D.Engine(PRM, f, prints=p, collect=1))
    assert len(a.fills_log) > 0 and a.fills_log == b.fills_log and a.st["A"].rw == b.st["A"].rw > 0


def danger_run(t_sell, score=None, k=1.0, **kw):
    ev = SNAP + quiet(T0 + 200, T0 + 120_000) + sell(t_sell, 0.) + quiet(t_sell + 200, t_sell + 5000)
    ev = sorted(ev, key=lambda e: e[0])
    return run(ev, lambda f, p: D.Engine(PRM, f, prints=p, score=score or Always(T0 + 100_000, T0 + 110_000), k=k, **kw))


def test_a_cancel_needs_the_delay_so_an_early_seller_still_fills_us():
    assert sum(q for *_, q, _ in danger_run(T0 + 100_100).fills_log) > 0


def test_a_cancel_that_landed_avoids_the_fill():
    assert danger_run(T0 + 100_600).fills_log == []


def test_only_after_a_reward_sample_is_known_can_an_order_be_cancelled():
    e = danger_run(T0 + 20_600, Always(T0 + 20_000, T0 + 21_000))
    assert e.windows == [] and len(e.fills_log) > 0


def test_no_cancel_while_the_loss_is_below_the_reward_at_stake():
    class Small(Always):
        def danger(self, x, size, t): return 1e-9
    assert danger_run(T0 + 100_600, Small(0, 0)).windows == []


def test_after_the_danger_a_new_order_is_placed_once():
    e = danger_run(T0 + 118_000)
    assert e.windows and all(T0 + 100_000 <= a and b <= T0 + 110_400 for *_, a, b in e.windows)
    first = [o for o in e.placed if o[1] == "bid" and o[0] < T0 + 118_000]      # a fill brings its own new order
    assert len(first) == 2 and first[1][0] >= T0 + 110_000


def test_given_windows_pull_the_side_and_nothing_else():
    w = {("A", "bid"): [(T0 + 100_000, T0 + 110_000)]}
    ev = lambda s: danger_run(T0 + 105_000, Always(0, 0), windows=w)
    assert ev(0).fills_log == [] and len(danger_run(T0 + 105_000, Always(0, 0), windows={("A", "ask"): w["A", "bid"]}).fills_log) > 0


def test_placebo_windows_move_20_minutes_inside_the_same_hour():
    h = 3_600_000 * 490_000
    assert D.shifted([("A", "bid", h + 1000, h + 3000)], h) == {("A", "bid"): [(h + 1_201_000, h + 1_203_000)]}
    assert D.shifted([("A", "bid", h + 3_000_000, h + 3_001_000)], h) == {("A", "bid"): [(h + 600_000, h + 601_000)]}


def test_a_placebo_window_over_the_end_of_the_hour_goes_on_at_its_start():
    h = 3_600_000 * 490_000
    assert D.shifted([("A", "bid", h + 2_000_000, h + 3_000_000)], h) == {("A", "bid"): [(h + 3_200_000, h + 3_600_000), (h, h + 600_000)]}


def test_loss_uses_the_last_mid_known_30_minutes_later():
    m = pd.DataFrame({"token": "A", "t": [T0, T0 + 1_700_000, T0 + 1_900_000], "mid": [.50, .44, .90]})
    f = pd.DataFrame({"token": ["A", "A"], "t": [T0 + 1000] * 2, "side": ["yes", "no"], "cost": [.49, .48], "size": [100., 100.]})
    assert np.allclose(D.losses(f, m, 1800), [5., -8.])            # cents a share: + = we lose


def test_loss_is_unknown_when_the_market_left_the_recording():
    m = pd.DataFrame({"token": "A", "t": [T0], "mid": [.50]}); f = pd.DataFrame({"token": ["A"], "t": [T0 + 1000], "side": ["yes"], "cost": [.49], "size": [1.]})
    assert np.isnan(D.losses(f, m, 1800)).all()


def test_fit_finds_the_chance_of_a_fill():
    r = np.random.default_rng(0); X = r.normal(size=(60_000, 3)); p = 1 / (1 + np.exp(-(-4 + 1.2 * X[:, 0]))); y = r.random(60_000) < p
    b = D.logistic(X, y.astype(float), np.ones(len(y)))
    assert abs(b[0] + 4) < .15 and abs(b[1] - 1.2) < .1 and abs(b[2]) < .1


def test_marks():
    good = np.full(16, 2.); bad = np.zeros(16)
    assert D.marks(good, bad)["PASS"] and not D.marks(bad - 1, bad)["PASS"] and not D.marks(good, good + 1)["PASS"]
    assert not D.marks(np.r_[100., np.full(15, -2.)], bad)["PASS"]


def test_a_state_is_filled_only_when_the_fill_comes_after_the_delay_and_within_10_s():
    r = pd.DataFrame({"token": "A", "side": ["bid", "bid", "bid", "ask"], "t": [T0, T0 + 9_900, T0 - 200, T0]}); f = pd.DataFrame({"token": ["A"], "side": ["yes"], "t": [T0 + 10_000]})
    assert D.label(r, f).tolist() == [1, 0, 1, 0]


def test_the_learned_score_says_what_it_was_taught():
    g = np.random.default_rng(0); n = 40_000; R = pd.DataFrame(g.normal(size=(n, 18)), columns=D.X); R["y"] = (g.random(n) < 1 / (1 + np.exp(3 - R.x0))).astype(float)
    P = pd.DataFrame(g.normal(size=(4000, 18)), columns=D.X); P["size"] = 100.; P["loss"] = 1 + 2 * P.x1 + g.normal(size=4000)
    s = D.Score(D.fit_model(R, P)); x = [0.] * 18; x[0] = 1.; x[1] = 1.
    assert abs(s.danger(x, 100, 0) - 100 * .03 / (1 + np.exp(2))) < .05


def test_the_extra_columns_are_18(): assert len(D.NAMES) == len(D.X) == 18


def test_fit_stays_stable_with_very_few_fills():
    g = np.random.default_rng(3); X = g.standard_t(2, size=(2500, 18)); y = np.zeros(2500); y[np.argsort(-X[:, 0] - X[:, 1])[:13]] = 1
    b = D.logistic(X, y, np.ones(2500), 10.); p = 1 / (1 + np.exp(-np.clip(b[0] + X @ b[1:], -30, 30)))
    assert abs(p.sum() - 13) < .5 and D.auc(y, p) > .95


def test_an_hour_without_fills_does_not_stop_the_losses(tmp_path, monkeypatch):
    monkeypatch.setattr(D, "H", tmp_path); o = tmp_path / "out/learn"; o.mkdir(parents=True); c = ["token", "t", "side", "cost"]
    D.pd.DataFrame([("a", 1000, "yes", .5)], columns=c).to_parquet(o / "pre_1.parquet"); D.pd.DataFrame([], columns=c).to_parquet(o / "pre_2.parquet")
    D.pd.DataFrame([("a", 500, .5), ("a", 1_500_000, .4)], columns=["token", "t", "mid"]).to_parquet(o / "mids_1.parquet")
    assert abs(D.losses(D.read("learn", "pre"), D.read("learn", "mids"), 1800)[0] - 10) < 1e-9
