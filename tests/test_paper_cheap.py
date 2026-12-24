import json, math, sys
from pathlib import Path

import numpy as np
import pytest
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cheap_rule as R
import paper_cheap as P

H, D = 3600, 86400
T0 = P.ts("2026-12-10T00:00:00Z")
TRUE = .5


class Clock:
    def __init__(self, t): self.t = t
    def __call__(self): return self.t


class Fake:
    """Bitcoin at `S`; 48 levels whose prices all agree on one volatility, unless `shift` moves one of them."""

    def __init__(self, clock):
        self.clock, self.S, self.fail, self.stale, self.results, self.closed = clock, 50_000.0, set(), False, {}, set()
        self.shift, self.asks, self.candle, self.calls, self.raw = {}, {}, None, 0, {}
        self.ms = {}
        for i, (ty, K, days) in enumerate([(t, k, d) for d in (30, 15, 60, 100) for t, ks in (("dip", (47, 46, 45, 44, 43, 42)), ("reach", (53, 54, 55, 56, 57, 58))) for k in ks]):
            self.ms[f"c{i}"] = dict(cid=f"c{i}", q=f"{ty} {K}", coin="bitcoin", ty=ty, K=K * 1000., start=T0 - 5 * D, end=T0 + days * D, tok=f"t{i}", ev="e",
                                    volume=1e5, rate=.01, exp=1., min_shares=5.)

    def _go(self, what):
        if what in self.fail:
            raise requests.ConnectionError(what)

    def markets(self): self._go("markets"); return {c: dict(m) for c, m in self.ms.items() if c not in self.closed}
    def true(self, m, t=None): return float(R.fair(self.S, m["K"], TRUE, m["end"] - (t or self.clock())))

    def books(self, toks):
        self._go("books"); self.calls += 1
        out = {}
        for c, m in self.ms.items():
            if m["tok"] in toks and c not in self.closed:
                p = min(max(self.true(m) + self.shift.get(c, 0), .02), .98)
                out[m["tok"]] = self.raw.get(c) or {"bids": [{"price": p - .005, "size": self.asks.get(c, 1000)}], "asks": [{"price": p + .005, "size": self.asks.get(c, 1000)}]}
        return out

    def prices(self): self._go("prices"); return {c: self.S for c in P.COINS}

    def candles(self, coin, step, n):
        self._go("candles")
        w, now = {"1m": 60, "5m": 300}[step], self.clock()
        first = (now // w - n + 1) * w
        return [(first + i * w, *((self.candle or (self.S, self.S)) if i == n - 1 else (self.S, self.S)), self.S) for i in range(n)]

    def history(self, tok, a, b):
        self._go("history")
        m = next(m for m in self.ms.values() if m["tok"] == tok)
        return [(t, self.true(m, t)) for t in np.arange(math.ceil(a / 1800) * 1800, b, 1800)]

    def result(self, cid): self._go("result"); return self.results.get(cid)
    def trades(self, cid): self._go("trades"); return []


def make(tmp_path, clock=None, web=None):
    clock = clock or Clock(T0)
    web = web or Fake(clock)
    bot = P.Bot(web, tmp_path / "out", clock, seed=1)
    bot.start()
    return bot, web, clock


def go(bot, clock, seconds, step=10):
    for _ in range(int(seconds // step)):
        clock.t += step
        bot.tick()


def lines(bot, name):
    f = bot.out / f"{name}.jsonl"
    return [json.loads(x) for x in f.read_text().splitlines()] if f.exists() else []


def held(bot):
    return {n: len(a["bets"]) for n, a in bot.st["accounts"].items()}


def cheap(web, clock, bot, cid="c6", by=-.04, coin=1.0):
    """The level becomes cheap for Yes; the coin moves `coin` percent."""
    web.shift[cid] = by
    web.S *= 1 + coin / 100


def test_quiet_market_buys_nothing_but_random(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 1800)
    assert held(bot) == dict(Control=0, Main=0, Strong=0, Experiment=0)
    assert all(w["usual"] == pytest.approx(0, abs=.003) and w["fair"] == pytest.approx(web.true(web.ms[c]), abs=.003) for c, w in bot.view.items())
    assert len(bot.view) == 48 and len(bot.st["random"]["bets"]) in (6, 8) and bot.st["accounts"]["Main"]["cash"] == 1000


def test_signal_buys_in_every_account(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60)
    cheap(web, clock, bot); go(bot, clock, 20)
    assert held(bot) == dict(Control=1, Main=1, Strong=1, Experiment=1)
    b = {n: a["bets"][0] for n, a in bot.st["accounts"].items()}
    ask = web.true(web.ms["c6"]) - .04 + .005
    assert b["Main"]["side"] == 0 and b["Main"]["price"] == pytest.approx(ask, abs=1e-3) and b["Main"]["shares"] * b["Main"]["price"] == pytest.approx(10)
    assert b["Strong"]["shares"] * b["Strong"]["price"] == pytest.approx(20) and b["Control"]["exit"] == "24h" and b["Main"]["exit"] == "smart"
    go(bot, clock, 1700); assert held(bot)["Main"] == 1                              # not again within 30 minutes


def test_cheap_without_coin_move(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot, coin=0, by=-.05); go(bot, clock, 20)
    assert sum(held(bot).values()) == 0
    cheap(web, clock, bot, coin=0, by=-.09); go(bot, clock, 20)
    assert held(bot) == dict(Control=0, Main=0, Strong=0, Experiment=1)


def test_move_against_us_is_no_signal(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot, coin=-1.); go(bot, clock, 20)
    assert held(bot)["Main"] == 0


def test_no_side(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot, by=+.04, coin=-1.); go(bot, clock, 20)
    b = bot.st["accounts"]["Main"]["bets"]
    assert len(b) == 1 and b[0]["side"] == 1 and b[0]["price"] == pytest.approx(1 - (web.true(web.ms["c6"]) + .04 - .005), abs=1e-3)


@pytest.mark.parametrize("how", ["candle", "price"])
def test_touched_level_is_left_alone(tmp_path, how):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60)
    if how == "candle":
        web.candle = (53_100., 50_000.)
    else:
        S, web.S = web.S, 53_100.
        clock.t += 5; bot.load_price(); web.S = S
    clock.t += 60
    bot.load_candles(); web.candle = None; cheap(web, clock, bot, by=-.09); go(bot, clock, 60)
    assert "c6" not in bot.view and len(bot.view) == 44 and sum(held(bot).values()) == 0


def test_old_coin_price_and_failing_sources(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); web.fail = {"prices"}; go(bot, clock, 30); cheap(web, clock, bot); go(bot, clock, 60)
    assert sum(held(bot).values()) == 0 and not bot.view
    web.fail = {"books"}; go(bot, clock, 60); assert sum(held(bot).values()) == 0
    web.fail = {"markets", "candles", "history", "trades", "result"}; go(bot, clock, 60)
    assert held(bot)["Main"] == 1 and {e["what"] for e in lines(bot, "errors")} >= {"price", "books", "candles"}


def test_offer_gone_at_the_second_look(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); real = web.books
    web.books = lambda t: real(t) if len(t) > 1 else {t[0]: {"bids": [{"price": .1, "size": 9}], "asks": [{"price": .9, "size": 900}]}}
    go(bot, clock, 20)
    s = lines(bot, "signals")
    assert sum(held(bot).values()) == 0 and len(s) == 1 and set(s[0]["why"].values()) == {"offer gone or too small"}


@pytest.mark.parametrize("raw", [{"bids": [], "asks": []}, {"bids": [{"price": .5, "size": 9}], "asks": []}, {"bids": [{"price": .6, "size": 9}], "asks": [{"price": .5, "size": 9}]}])
def test_broken_book_is_no_price(tmp_path, raw):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); web.raw["c6"] = raw; web.S *= 1.01; go(bot, clock, 60)
    assert sum(held(bot).values()) == 0 and "t6" not in bot.books


def test_sales_after_24_hours_and_smart_exit(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); go(bot, clock, 20)
    go(bot, clock, 24 * H - 600, 300); go(bot, clock, 480, 60); assert held(bot)["Control"] >= 1
    n = {k: [b["id"] for b in a["bets"]][0] for k, a in bot.st["accounts"].items()}
    go(bot, clock, 240, 60)                                                          # still cheap: only Control sells
    ids = lambda k: [b["id"] for b in bot.st["accounts"][k]["bets"]]
    assert n["Control"] not in ids("Control") and n["Main"] in ids("Main")
    assert next(b for b in bot.st["accounts"]["Main"]["bets"] if b["id"] == n["Main"])["checked"] == 1
    web.shift["c6"] = +.03; go(bot, clock, 24 * H, 300)                               # now dear: Main sells at 48 hours
    assert n["Main"] not in ids("Main")
    s = [t for t in lines(bot, "trades") if t["event"] == "sell" and t["bet"] == n["Main"]]
    assert len(s) == 1 and 48 * H <= s[0]["t"] - s[0]["bought"] <= 48 * H + 600 and s[0]["pl"] > 0


def test_everything_is_sold_after_five_days(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); go(bot, clock, 20)
    first = bot.st["accounts"]["Main"]["bets"][0]["id"]
    for _ in range(5 * 24):
        web.shift["c6"] = -.04; go(bot, clock, H, 900)
    s = [t for t in lines(bot, "trades") if t["event"] == "sell" and t["bet"] == first]
    assert len(s) == 1 and s[0]["t"] - s[0]["bought"] <= 120 * H + 1800


def test_a_bad_read_is_not_a_reason_to_sell(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); go(bot, clock, 20); one = bot.st["accounts"]["Main"]["bets"][0]["id"]
    go(bot, clock, 24 * H - 600, 300); go(bot, clock, 420, 60); web.fail = {"prices"}; go(bot, clock, 600)
    assert one in [b["id"] for b in bot.st["accounts"]["Main"]["bets"]]
    web.fail = set(); go(bot, clock, 60)
    assert next(b for b in bot.st["accounts"]["Main"]["bets"] if b["id"] == one)["checked"] == 1


def test_sale_in_parts(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); go(bot, clock, 20); web.asks["c6"] = 5; web.shift = {}
    n = bot.st["accounts"]["Control"]["bets"][0]["shares"]
    go(bot, clock, 24 * H, 300)
    k = [t for t in lines(bot, "trades") if t["event"] == "sell" and t["account"] == "Control"]
    assert k and k[0]["shares"] == 5
    go(bot, clock, 120)
    k = [t for t in lines(bot, "trades") if t["event"] == "sell" and t["account"] == "Control" and t["bet"] == k[0]["bet"]]
    assert sum(t["shares"] for t in k) == pytest.approx(n) and len(k) == math.ceil(n / 5)


@pytest.mark.parametrize("yes", [1.0, 0.0, .5])
def test_vanished_market_is_paid_out(tmp_path, yes):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); go(bot, clock, 20); sh = bot.st["accounts"]["Main"]["bets"][0]["shares"]; c0 = bot.st["accounts"]["Main"]["cash"]
    web.closed.add("c6"); go(bot, clock, 3700, 60)
    assert held(bot)["Main"] == 1                                                    # no result yet
    web.results["c6"] = yes; go(bot, clock, 360, 60)
    assert held(bot)["Main"] == 0 and bot.st["accounts"]["Main"]["cash"] == pytest.approx(c0 + sh * yes)


def test_stop_and_go_on(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); cheap(web, clock, bot); go(bot, clock, 20)
    before = json.dumps(bot.st["accounts"], sort_keys=True); bot.lock.release()
    bot, web, clock = make(tmp_path, clock, web)
    assert json.dumps(bot.st["accounts"], sort_keys=True) == before
    go(bot, clock, 60); assert held(bot)["Main"] == 1                                # no second buy
    bot.lock.release(); clock.t += 50 * H                                            # two days offline, still cheap
    bot, web, clock = make(tmp_path, clock, web); web.shift["c6"] = -.04
    one = bot.st["accounts"]["Main"]["bets"][0]["id"]
    assert all(R.usual_gap(L["gaps"], clock.t) is None for L in bot.st["levels"].values())       # old readings do not count
    go(bot, clock, 60)
    s = [t for t in lines(bot, "trades") if t["event"] == "sell"]
    assert [t["account"] for t in s if t["bought"] < clock.t - 49 * H] == ["Control"]
    assert next(b for b in bot.st["accounts"]["Main"]["bets"] if b["id"] == one)["checked"] == 2


def test_crash_between_log_and_state(tmp_path):
    bot, web, clock = make(tmp_path)
    go(bot, clock, 60); state = (bot.out / "state.json").read_bytes(); cheap(web, clock, bot); go(bot, clock, 20)
    assert lines(bot, "trades")
    with open(bot.out / "trades.jsonl", "a") as f: f.write('{"half')
    (bot.out / "state.json").write_bytes(state); bot.lock.release()                  # the state of before the buy
    bot, web, clock = make(tmp_path, clock, web)
    assert not lines(bot, "trades") and not lines(bot, "signals") and held(bot)["Main"] == 0
    web.S *= 1.01; go(bot, clock, 20)
    assert held(bot)["Main"] == 1 and len(lines(bot, "trades")) == 4


def test_reads_keep_their_rhythm_with_slow_answers(tmp_path):
    bot, web, clock = make(tmp_path); go(bot, clock, 60); n = {"books": 0, "prices": 0}
    for what, s in (("books", .8), ("prices", .3)):
        def slow(*a, f=getattr(web, what), what=what, s=s):
            clock.t += s; n[what] += 1
            return f(*a)
        setattr(web, what, slow)
    end = clock.t + 600
    bot.start = lambda: None
    bot.run(end, sleep=lambda x: setattr(clock, "t", clock.t + x))
    assert 58 <= n["books"] <= 61 and 118 <= n["prices"] <= 121


def test_second_copy_refuses(tmp_path):
    bot, web, clock = make(tmp_path)
    with pytest.raises(SystemExit):
        P.Bot(web, tmp_path / "out", clock)


def test_no_buys_after_the_last_day(tmp_path):
    clock = Clock(P.LAST_BUY - 100); web = Fake(clock)
    for m in web.ms.values(): m["end"] = P.LAST_BUY + 30 * D; m["start"] = P.LAST_BUY - 9 * D
    bot, web, clock = make(tmp_path, clock, web)
    go(bot, clock, 110); cheap(web, clock, bot); go(bot, clock, 60)
    assert sum(held(bot).values()) == 0


def test_cash_adds_up_with_the_log(tmp_path):
    bot, web, clock = make(tmp_path); r = np.random.default_rng(4); go(bot, clock, 60)
    for _ in range(30):
        web.shift = {f"c{r.integers(48)}": float(r.choice([-.05, .05])) for _ in range(3)}
        web.S = min(max(web.S * (1 + r.choice([-.006, .006])), 47_600), 52_400); go(bot, clock, 20); web.shift = {}; go(bot, clock, 2 * H, 900)
    T = lines(bot, "trades")
    assert len(T) > 40
    for n, a in bot.st["accounts"].items():
        buys = sum(t["usd"] + t["fee"] for t in T if t["account"] == n and t["event"] == "buy"); got = sum(t["got"] for t in T if t["account"] == n and t["event"] != "buy")
        assert a["cash"] == pytest.approx(1000 - buys + got)


def test_market_parser():
    m = dict(conditionId="x", question="Will Bitcoin dip to $45,000 in December?", clobTokenIds='["1","2"]', startDate="2026-12-01T05:07:17Z", endDate="2027-01-01T05:00:00Z",
             volume="73786.5", closed=False, feesEnabled=True, feeSchedule={"exponent": 1, "rate": .01}, orderMinSize=5)
    x = P.parse_market(m, "what-price-will-bitcoin-hit-in-december-2026")
    assert (x["ty"], x["K"], x["tok"], x["rate"], x["coin"]) == ("dip", 45000., "1", .01, "bitcoin")
    assert P.parse_market(dict(m, question="Will XRP reach $2.60 by December 31, 2026?"), "what-price-will-xrp-hit-before-2027")["K"] == 2.6
    assert P.parse_market(dict(m, question="Will Bitcoin reach $150k by March?"), "what-price-will-bitcoin-hit-x")["K"] == 150000
    assert P.parse_market(m, "what-price-will-ethbtc-hit-december-21-27-2026") is None and P.parse_market(dict(m, closed=True), "what-price-will-bitcoin-hit-x") is None
