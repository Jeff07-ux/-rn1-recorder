"""Read-only download of a fair random sample: python -m pmr.collect --markets 200 --out data/x
The same command goes on after a stop.

Markets are drawn by their number, not from a list of closed markets, so open, disputed and dead ones have the same
chance as the rest. Every number that was drawn is written down, also when no market answers to it.
"""
import argparse
import gzip
import json
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx
import pandas as pd

from .parse import epoch, parse_market, parse_trades, resolution_price

GAMMA, DATA = "https://gamma-api.polymarket.com", "https://data-api.polymarket.com/v2"
COLUMNS = ["ts", "yes_price", "size", "buys_yes", "role", "tx"]
NEEDED = ("transaction_hash", "proxy_wallet", "side", "token_id", "price", "size", "timestamp", "outcome_index")
EDGES = ("2024-01-01", "2024-07-01", "2025-01-01", "2025-07-01", "2026-01-01", "2026-04-01", "2026-07-01", "2026-10-01")


class Api:
    """GET with a request pace and repeats for busy answers. A refused request raises an error."""

    def __init__(self, transport=None, pause=0.05, tries=6):
        self.http = httpx.Client(transport=transport, timeout=30, headers={"User-Agent": "research-reader"})
        self.pause, self.tries, self.lock, self.next, self.bytes, self.calls = pause, tries, threading.Lock(), 0.0, 0, 0

    def get(self, url, params=None):
        for n in range(self.tries):
            with self.lock:
                wait = max(0.0, self.next - time.monotonic())
                self.next = max(self.next, time.monotonic()) + self.pause
            time.sleep(wait)
            try:
                r = self.http.get(url, params=params)
            except httpx.TransportError:
                if n == self.tries - 1:
                    raise
                time.sleep(self.pause * 20 * (n + 1))
                continue
            if (r.status_code == 429 or r.status_code >= 500) and n < self.tries - 1:
                time.sleep(float(r.headers.get("Retry-After", self.pause * 20 * (n + 1))))
                continue
            r.raise_for_status()
            with self.lock:
                self.bytes, self.calls = self.bytes + r.num_bytes_downloaded, self.calls + 1
            return r.json()


def draw_ids(lo, hi, n, seed):
    return random.Random(seed).sample(range(lo, hi), min(n, hi - lo))


def market_batch(api, ids):
    out = []
    for closed in ("true", "false"):                      # one request answers only one of the two groups
        out += api.get(f"{GAMMA}/markets", [("id", i) for i in ids] + [("closed", closed), ("limit", 100), ("include_tag", "true")])
    return out


def first_id_at(api, ts, lo, hi, width=60):
    """Market number that was reached at a date. Numbers grow with time but have holes of up to 250,000, so an empty
    block is followed upwards to the next markets: when those are too new, the date lies before the hole."""
    while hi - lo > width:
        mid, step, seen = (lo + hi) // 2, 0, []
        at = mid
        while not seen and at < hi:
            seen = [epoch(m["createdAt"]) for m in market_batch(api, range(at, min(at + width // 2, hi))) if m.get("createdAt")]
            last, step = at, max(width // 2, step * 2)
            at += step
        if seen and min(seen) < ts:
            lo = last
        else:
            hi = mid
    return lo


def all_trades(api, condition, taker_only, max_pages):
    rows, cursor = [], None
    for _ in range(max_pages):
        q = {"condition": condition, "limit": 1000, "taker_only": str(taker_only).lower()}
        a = api.get(f"{DATA}/trades", q | ({"cursor": cursor} if cursor else {}))
        rows += [{k: r.get(k) for k in NEEDED} for r in a["data"]]   # names and pictures of people are not kept
        cursor = a["pagination"]["next_cursor"]
        if not cursor:
            return rows, False
    return rows, True


def one_market(api, m, max_pages):
    both, cut = all_trades(api, m["condition_id"], False, max_pages)
    takers, cut2 = all_trades(api, m["condition_id"], True, max_pages)
    return pd.DataFrame(parse_trades(both, takers, m["yes_index"]), columns=COLUMNS).assign(market_id=m["market_id"]), cut or cut2


def download_parts(api, markets, folder, size=100, max_pages=200, workers=8, until=None):
    """Trades in parts of `size` markets. A part counts as finished when its status file exists and shows no failure."""
    folder.mkdir(parents=True, exist_ok=True)
    for part in range(-(-len(markets) // size)):
        block = markets[part * size:(part + 1) * size]
        t_file, s_file = folder / f"trades_{part:05d}.parquet", folder / f"status_{part:05d}.parquet"
        status = {m["market_id"]: None for m in block}
        kept = []
        if s_file.exists():
            old = pd.read_parquet(s_file)
            if old.market_id.tolist() != list(status):
                raise ValueError(f"{s_file.name} belongs to another list of markets")
            if old.failed.isna().all():
                continue
            good = old[old.failed.isna()]
            status |= {r["market_id"]: r for r in good.to_dict("records")}
            kept.append(pd.read_parquet(t_file))
        if until and time.time() > until:
            return False

        def job(m):
            try:
                rows, cut = one_market(api, m, max_pages)
                return rows, {"market_id": m["market_id"], "trade_rows": len(rows), "cut": cut, "failed": None}
            except (httpx.HTTPError, ValueError) as e:
                return None, {"market_id": m["market_id"], "trade_rows": 0, "cut": False, "failed": f"{type(e).__name__}: {e}"[:200]}
        with ThreadPoolExecutor(workers) as ex:
            for rows, st in ex.map(job, [m for m in block if status[m["market_id"]] is None]):
                status[st["market_id"]] = st
                if rows is not None and len(rows):
                    kept.append(rows)
        (pd.concat(kept) if kept else pd.DataFrame(columns=COLUMNS + ["market_id"])).to_parquet(t_file, compression="zstd", index=False)
        st = pd.DataFrame(list(status.values()))
        st.astype({"failed": "string"}).to_parquet(s_file, index=False)
        print(time.strftime("%H:%M:%S"), f"part {part + 1}/{-(-len(markets) // size)}", "rows", int(st.trade_rows.sum()), "cut", int(st.cut.sum()),
              "failed", int(st.failed.notna().sum()), "calls", api.calls, "MB", round(api.bytes / 1e6), flush=True)
    return True


def load_trades(folder):
    trades = [x for x in (pd.read_parquet(f) for f in sorted(folder.glob("trades_*.parquet"))) if len(x)]
    status = load_status(folder)
    return pd.concat(trades, ignore_index=True) if trades else pd.DataFrame(columns=COLUMNS + ["market_id"]), status


def draw(api, out, markets, seed):
    """Choose the markets once and save them. A second call reads the saved choice."""
    if (out / "about.json").exists():
        return pd.read_parquet(out / "chosen.parquet").astype(object).where(lambda d: d.notna(), None).to_dict("records")
    out.mkdir(parents=True, exist_ok=True)
    top = int(api.get(f"{GAMMA}/markets", {"limit": 1, "order": "id", "ascending": "false"})[0]["id"])
    with ThreadPoolExecutor(8) as ex:
        cuts = list(ex.map(lambda d: first_id_at(api, epoch(d + "T00:00:00Z"), 1, top), EDGES)) + [top + 1]
    per, kept, ledger = -(-markets // len(EDGES)), [], []
    with gzip.open(out / "markets_raw.jsonl.gz", "wt", encoding="utf8") as raw, ThreadPoolExecutor(8) as ex:
        for k, (lo, hi) in enumerate(zip(cuts, cuts[1:])):
            ids, got = draw_ids(lo, hi, 400 * per, seed + k), 0
            for i in range(0, len(ids), 1000):
                block = ids[i:i + 1000]
                found = {int(m["id"]): m for b in ex.map(lambda j: market_batch(api, block[j:j + 50]), range(0, len(block), 50)) for m in b}
                for n in block:
                    if got >= per:
                        break
                    m = parse_market(found[n]) if n in found else None
                    why = "no such market" if not m else "not Yes/No" if not m["is_yes_no"] else "no trades" if m["volume_shares"] <= 0 else "taken"
                    ledger.append({"market_id": n, "period": EDGES[k], "first_id": lo, "last_id": hi, "why": why, "state": m["state"] if m else None})
                    if why == "taken":
                        got += 1
                        kept.append(m | {"period": EDGES[k]})
                        raw.write(json.dumps(found[n]) + "\n")
                if got >= per:
                    break
            print(time.strftime("%H:%M:%S"), EDGES[k], "taken", got, "of", per, "calls", api.calls, flush=True)
    random.Random(seed).shuffle(kept)                       # a stopped run is then still a fair mix of all periods
    pd.DataFrame(ledger).to_parquet(out / "drawn.parquet")
    pd.DataFrame(kept).to_parquet(out / "chosen.parquet")
    note = {"made_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seed": seed, "first_ids": dict(zip(EDGES, cuts)), "top_id": top}
    (out / "about.json").write_text(json.dumps(note, indent=1), encoding="utf8")
    return kept


def add_results(api, kept, status):
    """Join the resolver's own record, asked in blocks of 20, and the state of each download."""
    blocks = [kept[i:i + 20] for i in range(0, len(kept), 20)]
    with ThreadPoolExecutor(6) as ex:
        answers = ex.map(lambda b: api.get(f"{DATA}/resolutions", {"condition": ",".join(m["condition_id"] for m in b)})["data"], blocks)
        found = {r["condition_id"]: r for a in answers for r in a}
    st = status.set_index("market_id")
    return pd.DataFrame([m | {"resolver_status": (r := found.get(m["condition_id"]) or {}).get("status"), "resolver_payout": resolution_price(r.get("price")),
                              "was_disputed": r.get("was_disputed"), "trades_cut": bool(st.cut[m["market_id"]]),
                              "failed": st.failed[m["market_id"]] if pd.notna(st.failed[m["market_id"]]) else None} for m in kept])


def run(out, markets, seed, max_pages, hours):
    api = Api()
    kept = draw(api, out, markets, seed)
    if not download_parts(api, kept, out / "trades", max_pages=max_pages, until=time.time() + hours * 3600):
        print("stopped by the time limit; run the same command again to go on")
        return
    status = load_status(out / "trades")
    add_results(api, kept, status).to_parquet(out / "markets.parquet")
    print("finished: markets", len(kept), "| rows", int(status.trade_rows.sum()), "| cut", int(status.cut.sum()), "| failed", int(status.failed.notna().sum()))


def load_status(folder):
    return pd.concat([pd.read_parquet(f) for f in sorted(folder.glob("status_*.parquet"))], ignore_index=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--markets", type=int, default=200)
    p.add_argument("--seed", type=int, default=20261224)
    p.add_argument("--max-pages", type=int, default=200)
    p.add_argument("--hours", type=float, default=8)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    run(a.out, a.markets, a.seed, a.max_pages, a.hours)
