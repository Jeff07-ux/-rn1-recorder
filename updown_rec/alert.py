"""Is the recording alive and healthy? Prints the problems; exit 1 when there are any. Reads only the public release list and the newest health file.

  python alert.py <owner/repo> <prefix>
"""
import json
import os
import sys
import tempfile
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pyarrow.parquet as pq

LATE_MIN = 100          # an hour is uploaded at most about 15 minutes after it ends


def get(url: str) -> bytes:
    h = {"User-Agent": "recorder-alert"}
    if os.environ.get("GH_TOKEN") and url.startswith("https://api.github.com/"):
        h["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60) as r:
        return r.read()


def problems(health: list[dict]) -> list[str]:
    out, per = [], {}
    for r in health:
        if r["event"] == "minute":
            per.setdefault(r["stream"], []).append(r)
    for s in ("book", "binance_spot_quotes", "binance_fut_quotes", "binance_spot_trades"):
        rows = per.get(s, [])
        if not rows:
            out.append(f"{s}: no data in the newest hour")
        elif (q := max(r["quiet_ms"] or 0 for r in rows)) > 120_000:
            out.append(f"{s}: silent for {q / 1000:.0f} s")
    miss = sum(r["n"] or 0 for r in health if r["event"] == "jump")
    if miss > 100:
        out.append(f"{miss} order book messages missing")
    clock = [abs(r["delay_ms"]) for r in health if r["event"] == "clock" and r["delay_ms"] is not None]
    if clock and min(clock) > 100:
        out.append(f"clock wrong by {min(clock):.0f} ms")
    if any(r["event"] == "polybolt_error" for r in health):
        out.append("Chainlink price feed refused the login")
    return out


def main(repo: str, prefix: str) -> list[str]:
    now, assets = time.time(), []
    for back in (0, 1):
        day = datetime.fromtimestamp(now - back * 86400, timezone.utc).strftime("%Y%m%d")
        try:
            rel = json.loads(get(f"https://api.github.com/repos/{repo}/releases/tags/{prefix}-{day}"))
            for page in range(1, 5):
                a = json.loads(get(rel["assets_url"] + f"?per_page=100&page={page}"))
                assets += a
                if len(a) < 100:
                    break
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
    if not assets:
        return ["no recording found for today or yesterday"]
    age = (now - max(datetime.fromisoformat(a["created_at"].replace("Z", "+00:00")).timestamp() for a in assets if "_book_" in a["name"])) / 60
    out = [f"last order book file is {age:.0f} minutes old"] if age > LATE_MIN else []
    f = max((a for a in assets if "_health_" in a["name"]), key=lambda a: a["created_at"])
    p = Path(tempfile.mkdtemp()) / "h.parquet"
    p.write_bytes(get(f["browser_download_url"]))
    print("newest:", f["name"], "| book file age", round(age), "min")
    return out + problems(pq.read_table(p).to_pylist())


if __name__ == "__main__":
    bad = main(*sys.argv[1:3])
    print("\n".join(bad) or "all good")
    sys.exit(bool(bad))
