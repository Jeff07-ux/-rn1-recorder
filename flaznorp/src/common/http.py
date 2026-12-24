"""Async read-only HTTP: per-host rate limits, Retry-After, backoff."""
from __future__ import annotations

import asyncio
import time
from collections import deque

import aiohttp
import orjson

DATA = "https://data-api.polymarket.com/v2"
GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"


class Limiter:
    def __init__(self, n: int, per: float):
        self.n, self.per, self.calls, self.lock = n, per, deque(), asyncio.Lock()

    async def wait(self) -> None:
        async with self.lock:
            while True:
                now = time.monotonic()
                while self.calls and now - self.calls[0] >= self.per:
                    self.calls.popleft()
                if len(self.calls) < self.n:
                    self.calls.append(now)
                    return
                await asyncio.sleep(self.per - (now - self.calls[0]) + 0.005)


class HttpError(Exception):
    def __init__(self, status: int, text: str):
        super().__init__(f"HTTP {status}: {text[:200]}")
        self.status = status


class Http:
    """About 70% of the published limits, because other programs may share this IP address."""

    def __init__(self, timeout: float = 30):
        self.limits = {DATA + "/trades": Limiter(210, 10), DATA + "/activity": Limiter(140, 10),
                       DATA: Limiter(400, 10), GAMMA: Limiter(200, 10), CLOB: Limiter(100, 10),
                       "https://api.elections.kalshi.com": Limiter(3, 1), "https://site.api.espn.com": Limiter(5, 1)}
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        self.session: aiohttp.ClientSession | None = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(timeout=self.timeout, connector=aiohttp.TCPConnector(limit=40))
        return self

    async def __aexit__(self, *a):
        await self.session.close()

    async def get(self, url: str, params=None, tries: int = 5):
        lim = next((v for k, v in self.limits.items() if url.startswith(k)), None)
        for i in range(tries):
            if lim:
                await lim.wait()
            try:
                async with self.session.get(url, params=params) as r:
                    body = await r.read()
                    if r.status == 200:
                        return orjson.loads(body)
                    if r.status not in (408, 425, 429) and r.status < 500 or i == tries - 1:
                        raise HttpError(r.status, body.decode("utf8", "replace"))
                    delay = float(r.headers.get("Retry-After") or 0) or 0.5 * 2**i
            except (aiohttp.ClientError, asyncio.TimeoutError, orjson.JSONDecodeError):
                if i == tries - 1:
                    raise
                delay = 0.5 * 2**i
            await asyncio.sleep(min(delay, 30))
