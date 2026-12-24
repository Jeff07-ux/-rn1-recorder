"""The four paper accounts of the cheap-level test. An account is a plain dictionary, so it can be saved as JSON at any moment. No real money."""
START, STOP_BELOW, DAY = 1000.0, 500.0, 86400
ACCOUNTS = {
    "Control": dict(kinds=("main",), exit="24h", usd=10.0),
    "Main": dict(kinds=("main",), exit="smart", usd=10.0),
    "Strong": dict(kinds=("main",), exit="smart", share=.02, most=100.0),
    "Experiment": dict(kinds=("main", "extra"), exit="smart", usd=10.0),
}


def new(name):
    return dict(name=name, cash=START, bets=[], recent=[], day=None, day_value=START, stopped=False, n=0)


def value(acc, marks):
    """marks: {market: middle price of Yes}. A bet without a price counts at what was paid for it."""
    v = acc["cash"]
    for b in acc["bets"]:
        m = marks.get(b["cid"])
        v += b["shares"] * (b["price"] if m is None else m if b["side"] == 0 else 1 - m)
    return v


def new_day(acc, marks, now):
    if acc["day"] != int(now // DAY):
        acc["day"], acc["day_value"] = int(now // DAY), value(acc, marks)


def check_stop(acc, marks):
    acc["stopped"] = acc["stopped"] or value(acc, marks) < STOP_BELOW


def stake(acc):
    r = ACCOUNTS[acc["name"]]
    return min(r["usd"] if "usd" in r else min(r["share"] * acc["day_value"], r["most"]), acc["cash"] / 1.02)


def may_buy(acc, cid, side, now, kind):
    """Empty text, or why not."""
    if kind not in ACCOUNTS[acc["name"]]["kinds"]:
        return "other signal"
    if acc["stopped"]:
        return "stopped"
    t = [x[2] for x in acc["recent"] if x[0] == cid and x[1] == side]
    if t and now - max(t) < 1800:
        return "30 minutes"
    if sum(x // DAY == now // DAY for x in t) >= 3:
        return "3 a day"
    return "" if stake(acc) >= 5 else "no cash"


def buy(acc, info, fill, now):
    acc["n"] += 1
    bet = dict(info, id=f"{acc['name']}-{acc['n']}", t=now, shares=fill.shares, price=fill.price, cost=fill.usd + fill.fee, checked=0, selling=False)
    acc["cash"] -= bet["cost"]
    acc["bets"].append(bet)
    acc["recent"] = [x for x in acc["recent"] if now - x[2] < 2 * DAY] + [[info["cid"], info["side"], now]]
    return bet


def _close(acc, bet, shares, got, now, how, price):
    part = min(shares / bet["shares"], 1.0)
    cost = bet["cost"] * part
    acc["cash"] += got
    if part > 1 - 1e-9:
        acc["bets"] = [b for b in acc["bets"] if b["id"] != bet["id"]]
    else:
        bet["shares"] -= shares
        bet["cost"] -= cost
    return dict(account=acc["name"], bet=bet["id"], cid=bet["cid"], side=bet["side"], kind=bet["kind"], bought=bet["t"], t=now, how=how,
                shares=shares, paid=bet["price"], price=price, cost=cost, got=got, pl=got - cost)


def sell(acc, bet, fill, now):
    return _close(acc, bet, fill.shares, fill.usd - fill.fee, now, "sold", fill.price)


def payout(acc, bet, yes, now):
    """yes: what one Yes share pays at the end (1, 0, or 0.5 when Polymarket splits)."""
    w = yes if bet["side"] == 0 else 1 - yes
    return _close(acc, bet, bet["shares"], bet["shares"] * w, now, "ended", w)
