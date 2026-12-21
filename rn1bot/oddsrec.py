"""Free in-play odds and score recorder (2026-12-21), the fair-value side for the Flaznorp study.

Read-only, no account, no orders. Three free sources, polled in threads, change-only records:
  pinnacle  guest.api.arcadia.pinnacle.com (the public key pinnacle.com's own web page sends; unofficial):
            live matchups every 60 s, live straight markets (moneyline / spread / total / team_total, full game
            and first half) every PIN_S seconds; a market row is written when its version changes.
  kalshi    api.elections.kalshi.com public market data: open events of the game series in KALSHI_SERIES,
            refreshed every 120 s; markets of games from 5 h before to 1.5 h after their expected end (occurrence_datetime) every KALSHI_S
            seconds; a row is written when bid / ask / last / volume change.
  espn      site.api.espn.com scoreboards of ESPN_LEAGUES every ESPN_S seconds; a row is written when the
            state / clock / period / score of a game changes.
Output: <root>/<YYYYMMDD>/<HH>_odds_<source>.jsonl.gz, one JSON object per line {"t": receive time, "k": kind,
"d": data}; written as .tmp and renamed when the hour closes (upload_hours.py skips .tmp files).
Usage: python -m rn1bot.oddsrec --hours 5.5 [--root data/recorder]"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

PIN = "https://guest.api.arcadia.pinnacle.com/0.1"
PIN_KEY = "CmX2KcMrXuFmNg6YFbmTxE0y9CIrOi0R"     # public web key embedded in pinnacle.com, not an account secret
PIN_SPORTS = {29: "soccer", 4: "basketball"}
PIN_S = 4
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
KALSHI_S = 5
KALSHI_SERIES = ["KXLALIGAGAME", "KXNBAGAME", "KXSERIEAGAME", "KXEPLGAME", "KXBUNDESLIGAGAME", "KXLIGAPORTUGALGAME",
                 "KXBELGIANPLGAME", "KXSAUDIPLGAME", "KXNCAAMBGAME", "KXLALIGA2GAME", "KXEREDIVISIEGAME",
                 "KXALEAGUEGAME", "KXUCLGAME", "KXUELGAME", "KXUECLGAME", "KXLIGUE1GAME", "KXSUPERLIGGAME",
                 "KXEFLCHAMPIONSHIPGAME", "KXSERIEBGAME", "KXBUNDESLIGA2GAME", "KXINDSLGAME", "KXEUROLEAGUEGAME"]
ESPN = "https://site.api.espn.com/apis/site/v2/sports"
ESPN_S = 15
ESPN_LEAGUES = [("soccer", x) for x in ("esp.1", "ita.1", "eng.1", "ger.1", "por.1", "bel.1", "ksa.1", "esp.2",
                                         "ned.1", "aus.1", "fra.1", "tur.1", "eng.2", "ita.2", "ger.2", "ind.1",
                                         "uefa.champions", "uefa.europa", "uefa.europa.conf")] + \
               [("basketball", "nba"), ("basketball", "mens-college-basketball")]


class HourWriter:
    """Thread-safe gzip JSON-lines writer that rotates every UTC hour."""

    def __init__(self, root: Path, source: str):
        self.root, self.source, self.lock = root, source, threading.Lock()
        self.key, self.fh, self.path = None, None, None
        self.n = 0

    def _rotate(self, now: datetime) -> None:
        key = now.strftime("%Y%m%d_%H")
        if key == self.key:
            return
        self.close()
        d = self.root / key[:8]
        d.mkdir(parents=True, exist_ok=True)
        self.path = d / f"{key[9:]}_odds_{self.source}.jsonl.gz"
        tmp = self.path.with_name(self.path.name + ".tmp")
        self.fh, self.key = gzip.open(tmp, "at", encoding="utf-8"), key

    def write(self, kind: str, data) -> None:
        now = datetime.now(timezone.utc)
        with self.lock:
            self._rotate(now)
            self.fh.write(json.dumps({"t": round(now.timestamp(), 3), "k": kind, "d": data},
                                     separators=(",", ":")) + "\n")
            self.n += 1

    def close(self) -> None:
        if self.fh:
            self.fh.close()
            tmp = self.path.with_name(self.path.name + ".tmp")
            if self.path.exists():      # a second run in the same hour: keep both
                self.path = self.path.with_name(self.path.name.replace(".jsonl.gz", f"_{int(time.time())}.jsonl.gz"))
            tmp.rename(self.path)
            self.fh = None


def _get(s: requests.Session, url: str, params=None, headers=None, log=None):
    try:
        r = s.get(url, params=params, headers=headers, timeout=20)
        if r.status_code == 200:
            return r.json()
        if r.status_code == 429:
            time.sleep(3)
        if log:
            log.write("error", {"url": url, "status": r.status_code, "body": r.text[:200]})
    except (requests.RequestException, ValueError) as e:
        if log:
            log.write("error", {"url": url, "err": str(e)[:200]})
    return None


def _h(x) -> str:
    return hashlib.md5(json.dumps(x, sort_keys=True).encode()).hexdigest()


def pinnacle(w: HourWriter, stop: threading.Event) -> None:
    s, hdr = requests.Session(), {"X-API-Key": PIN_KEY, "Accept": "application/json"}
    seen_ver: dict[str, int] = {}
    seen_mu: dict[int, str] = {}
    last_mu = 0.0
    while not stop.is_set():
        t0 = time.time()
        if t0 - last_mu >= 60:
            for sid, name in PIN_SPORTS.items():
                mu = _get(s, f"{PIN}/sports/{sid}/matchups/live", headers=hdr, log=w) or []
                for m in mu:
                    keep = {k: m.get(k) for k in ("id", "parentId", "type", "startTime", "units", "isLive",
                                                  "participants", "special", "periods")}
                    keep["league"] = (m.get("league") or {}).get("name")
                    keep["sport"] = name
                    h = _h(keep)
                    if seen_mu.get(m["id"]) != h:
                        seen_mu[m["id"]] = h
                        w.write("matchup", keep)
            last_mu = t0
        for sid in PIN_SPORTS:
            for q in _get(s, f"{PIN}/sports/{sid}/markets/live/straight", headers=hdr, log=w) or []:
                k = f"{q.get('matchupId')}|{q.get('key')}"
                if seen_ver.get(k) != q.get("version"):
                    seen_ver[k] = q.get("version")
                    w.write("market", q)
        stop.wait(max(0.0, PIN_S - (time.time() - t0)))


def kalshi(w: HourWriter, stop: threading.Event) -> None:
    s = requests.Session()
    events: dict[str, float] = {}          # event ticker -> game start (unix)
    seen: dict[str, tuple] = {}
    last_disc = 0.0
    while not stop.is_set():
        t0 = time.time()
        if t0 - last_disc >= 120:
            for ser in KALSHI_SERIES:
                body = _get(s, f"{KALSHI}/events", {"series_ticker": ser, "status": "open", "limit": 200,
                                                    "with_nested_markets": "true"}, log=w) or {}
                for e in body.get("events") or []:
                    ms = e.get("markets") or []
                    occ = next((m.get("occurrence_datetime") for m in ms if m.get("occurrence_datetime")), None)
                    if occ:
                        events[e["event_ticker"]] = (ser, datetime.fromisoformat(occ.replace("Z", "+00:00")).timestamp())
                time.sleep(0.6)               # unauthenticated reads answer 429 above a few per second
            last_disc = t0
        # occurrence_datetime is the expected END of the game (NBA: tip-off + 3 h), not the start
        live = {e for e, (_, end) in events.items() if end - 5 * 3600 <= t0 <= end + 5400}
        for ser in sorted({events[e][0] for e in live}):   # one call per series with a game on
            body = _get(s, f"{KALSHI}/markets", {"series_ticker": ser, "status": "open", "limit": 1000}, log=w) or {}
            for m in body.get("markets") or []:
                if m.get("event_ticker") not in live:
                    continue
                row = {k: m.get(k) for k in ("ticker", "event_ticker", "yes_sub_title", "status", "yes_bid_dollars",
                                             "yes_ask_dollars", "last_price_dollars", "volume_fp",
                                             "occurrence_datetime", "result")}
                sig = tuple(row.values())
                if seen.get(m["ticker"]) != sig:
                    seen[m["ticker"]] = sig
                    w.write("market", row)
            time.sleep(0.4)
        stop.wait(max(0.0, KALSHI_S - (time.time() - t0)))


def espn(w: HourWriter, stop: threading.Event) -> None:
    s = requests.Session()
    seen: dict[str, str] = {}
    while not stop.is_set():
        t0 = time.time()
        for sport, lg in ESPN_LEAGUES:
            body = _get(s, f"{ESPN}/{sport}/{lg}/scoreboard", log=w) or {}
            for ev in body.get("events") or []:
                comp = (ev.get("competitions") or [{}])[0]
                st = ev.get("status") or comp.get("status") or {}
                state = (st.get("type") or {}).get("state")
                if state not in ("in", "post"):
                    continue
                row = {"league": lg, "id": ev.get("id"), "name": ev.get("name"), "date": ev.get("date"),
                       "state": state, "detail": (st.get("type") or {}).get("detail"), "clock": st.get("displayClock"),
                       "period": st.get("period"),
                       "teams": [(c.get("homeAway"), (c.get("team") or {}).get("displayName"), c.get("score"))
                                 for c in comp.get("competitors") or []]}
                h = _h(row)
                if seen.get(row["id"]) != h:
                    seen[row["id"]] = h
                    w.write("score", row)
        stop.wait(max(0.0, ESPN_S - (time.time() - t0)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=5.5)
    ap.add_argument("--root", default="data/recorder")
    ap.add_argument("--sources", default="kalshi,espn")   # pinnacle guest is CDN-cached (max-age 905 s): stale in-play
    a = ap.parse_args()
    root, stop = Path(a.root), threading.Event()
    fns = {"pinnacle": pinnacle, "kalshi": kalshi, "espn": espn}
    writers, threads = {}, []
    for name in a.sources.split(","):
        writers[name] = HourWriter(root, name)

        def run(fn=fns[name], w=writers[name]):
            while not stop.is_set():          # restart a source after an unexpected crash
                try:
                    fn(w, stop)
                except Exception as e:  # noqa: BLE001
                    w.write("error", {"crash": repr(e)[:300]})
                    stop.wait(10)
        t = threading.Thread(target=run, daemon=True)
        t.start()
        threads.append(t)
    end = time.time() + a.hours * 3600
    try:
        while time.time() < end:
            time.sleep(min(60, max(1, end - time.time())))
            print(f"[{datetime.now(timezone.utc):%H:%M}] " + ", ".join(f"{k} {w.n}" for k, w in writers.items()),
                  flush=True)
    except KeyboardInterrupt:
        pass
    stop.set()
    for t in threads:
        t.join(timeout=25)
    for w in writers.values():
        with w.lock:
            w.close()


if __name__ == "__main__":
    main()
