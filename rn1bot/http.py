"""Read-only HTTP client for the public Polymarket APIs.

- Sliding-window rate limiter per route family (about 80% of the published limits).
- Honours Retry-After on 429/503 and backs off exponentially on network errors and 5xx.
- Optional raw-response archive: every successful body can be written (gzip JSON, with the
  request URL, params and fetch time) before it is parsed, so results can be audited.
- Cursor pagination helper for the v2 envelope ({data, pagination.next_cursor}).

This module never signs or submits orders. Order submission lives only in
rn1bot.execution.LiveExecutor, behind the LIVE safety gates.
"""
from __future__ import annotations

import gzip
import json
import os
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

import requests

DATA_API = "https://data-api.polymarket.com"
GAMMA_API = "https://gamma-api.polymarket.com"
CLOB_API = "https://clob.polymarket.com"
USER_AGENT = "rn1-copybot-research/2.0"


class RateLimiter:
    def __init__(self, n: int, per: float):
        self.n, self.per = n, per
        self.calls: list[float] = []
        self.lock = threading.Lock()

    def wait(self) -> None:
        while True:
            with self.lock:
                now = time.monotonic()
                self.calls = [t for t in self.calls if now - t < self.per]
                if len(self.calls) < self.n:
                    self.calls.append(now)
                    return
                sleep = self.per - (now - self.calls[0]) + 0.01
            time.sleep(max(sleep, 0.01))


LIMITERS: dict[str, RateLimiter] = {
    "trades": RateLimiter(240, 10),
    "activity": RateLimiter(160, 10),
    "positions": RateLimiter(90, 10),
    "prices": RateLimiter(150, 10),
    "data": RateLimiter(300, 10),
    "gamma": RateLimiter(200, 10),
    "clob": RateLimiter(100, 10),
}


class HttpError(Exception):
    def __init__(self, status: int, body: str, url: str):
        super().__init__(f"HTTP {status} {url}: {body[:300]}")
        self.status, self.body, self.url = status, body, url


def utcnow_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Http:
    def __init__(self, raw_dir: Path | None = None, error_log: Path | None = None,
                 sleep=time.sleep, session_factory=requests.Session):
        self.raw_dir = raw_dir
        self.error_log = error_log
        self._sleep = sleep
        self._factory = session_factory
        self._local = threading.local()
        self._err_lock = threading.Lock()

    def _session(self) -> requests.Session:
        s = getattr(self._local, "s", None)
        if s is None:
            s = self._factory()
            s.headers.update({"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"})
            self._local.s = s
        return s

    def _log(self, kind: str, **kw: Any) -> None:
        if not self.error_log:
            return
        with self._err_lock:
            self.error_log.parent.mkdir(parents=True, exist_ok=True)
            with open(self.error_log, "a", encoding="utf8") as f:
                f.write(json.dumps({"ts": utcnow_iso(), "kind": kind, **kw}, default=str) + "\n")

    def get(self, url: str, params: Any = None, limiter: str = "data", retries: int = 8,
            timeout: float = 60, raw_name: str | None = None) -> Any:
        lim = LIMITERS.get(limiter, LIMITERS["data"])
        delay = 1.0
        last: Exception | None = None
        for attempt in range(retries):
            lim.wait()
            try:
                r = self._session().get(url, params=params, timeout=timeout)
            except requests.RequestException as e:
                last = e
                self._log("network", url=url, params=params, attempt=attempt, error=str(e))
                self._sleep(delay)
                delay = min(delay * 2, 60)
                continue
            if r.status_code == 200:
                body = r.json()
                if raw_name and self.raw_dir:
                    self.write_raw(self.raw_dir / raw_name, body, {"url": url, "params": params})
                return body
            if r.status_code in (429, 500, 502, 503, 504):
                ra = r.headers.get("Retry-After")
                try:
                    wait = float(ra) if ra is not None else delay
                except ValueError:
                    wait = delay
                self._log("retryable", url=url, params=params, status=r.status_code,
                          attempt=attempt, body=r.text[:300])
                self._sleep(max(wait, 0.2))
                delay = min(delay * 2, 60)
                last = HttpError(r.status_code, r.text, url)
                continue
            raise HttpError(r.status_code, r.text, r.url)
        raise RuntimeError(f"giving up after {retries} attempts: {url} {params}: {last}")

    @staticmethod
    def write_raw(path: Path, payload: Any, meta: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".tmp")
        env = {"_meta": {**meta, "fetched_at": utcnow_iso()}, "payload": payload}
        with gzip.open(tmp, "wt", encoding="utf8") as f:
            json.dump(env, f, separators=(",", ":"))
        os.replace(tmp, path)

    def paginate(self, url: str, params: dict, limiter: str, raw_prefix: str | None = None,
                 max_pages: int | None = None, stop=None) -> Iterator[list[dict]]:
        """Follow pagination.next_cursor until null. Re-sends identical filters on every page
        (the v2 feed cursors carry only the seek anchor). `stop(page)` may end the walk early,
        e.g. once a page lies wholly outside the wanted window (the cursor ignores start/end)."""
        cursor = None
        page_no = 0
        while True:
            p = dict(params)
            if cursor:
                p["cursor"] = cursor
            raw_name = f"{raw_prefix}/page_{page_no:06d}.json.gz" if raw_prefix else None
            body = self.get(url, p, limiter=limiter, raw_name=raw_name)
            rows = body.get("data") or []
            yield rows
            page_no += 1
            pag = body.get("pagination") or {}
            cursor = pag.get("next_cursor")
            if not cursor or not pag.get("has_more", True):
                return
            if max_pages and page_no >= max_pages:
                return
            if stop and stop(rows):
                return
