"""Phase 0 gate: gap share, REST agreement and file replay.   python -m recorder.verify [YYYYMMDD ...]"""
from __future__ import annotations

import gzip
import sys
from pathlib import Path

import orjson
import pyarrow.parquet as pq

from common.config import load

from .hub import BROKEN, CHANGE, LEVEL, SNAPSHOT


def replay(day: Path, hours: str = "*") -> tuple[dict, int]:
    """Rebuild books from files: ({token id: (bids, asks, seq)}, sequence holes that no marker explains)."""
    books: dict[int, list] = {}
    holes = 0
    files = sorted(day.glob(f"{hours}_book*.parquet"), key=lambda p: (p.name[:2], len(p.name) > 15, p.name))
    for p in files:
        t = pq.read_table(p, columns=["tok", "kind", "side", "price", "size", "seq"])
        for tok, kind, side, price, size, seq in zip(*(c.to_pylist() for c in t.columns)):
            if kind == SNAPSHOT:
                books[tok] = [{}, {}, seq]
            elif kind == BROKEN:
                books.pop(tok, None)
            elif tok in books and kind in (CHANGE, LEVEL):
                b = books[tok]
                if kind == CHANGE:
                    holes += seq != b[2] + 1
                    b[2] = seq
                if size > 0:
                    b[side][price] = size
                else:
                    b[side].pop(price, None)
    return {k: tuple(v) for k, v in books.items()}, holes


def dark_seconds(minutes: list[dict]) -> tuple[float, float]:
    """(seconds covered, seconds without a live feed), counting time between a crash and the next start."""
    if not minutes:
        return 0.0, 0.0
    first = minutes[0]["rt"] - minutes[0]["d"]["up_s"]
    dark, prev = 0.0, None
    for m in minutes:
        if prev is not None and m["d"]["up_s"] < prev["d"]["up_s"]:          # a new process
            dark += (prev["d"]["dark_s"] or 0) + max(0.0, m["rt"] - m["d"]["up_s"] - prev["rt"])
        prev = m
    return minutes[-1]["rt"] - first, dark + (prev["d"]["dark_s"] or 0)


def read_stream(day: Path, stream: str) -> list[dict]:
    return [orjson.loads(x) for p in sorted(day.glob(f"??_{stream}.jsonl.gz")) for x in gzip.open(p, "rb")]


def main() -> None:
    root = load().data / "recorded"
    days = [root / d for d in sys.argv[1:]] or sorted(p for p in root.iterdir() if p.is_dir())
    health = [h for d in days for h in read_stream(d, "health")]
    minutes = [h for h in health if h["d"]["k"] == "minute"]
    covered, dark = dark_seconds(minutes)
    last = minutes[-1]["d"]
    print(f"covered {covered / 3600:.2f} h, no live book feed {dark:.1f} s = {100 * dark / max(covered, 1):.4f}% (gate < 0.1%)")
    print("missed sequence numbers (current process):", last["missed_seq"], "| REST checks:", last["rest"])
    print("restarts:", last["restarts"], "| message lag ms p50/p95/p99:", last["lag_ms"])
    print("largest clock corrections, s:", sorted((abs(h["d"]["offset_s"]) for h in health if h["d"]["k"] == "clock"))[-3:])
    size = sum(p.stat().st_size for d in days for p in d.iterdir())
    print(f"disk {size / 1e6:.0f} MB = {size / 1e9 / max(covered, 1) * 86400:.2f} GB/day")
    newest = sorted(days[-1].glob("*_book*.parquet"))[-1].name[:2]
    print(f"replay of hour {newest}: books, unexplained holes =", (lambda r: (len(r[0]), r[1]))(replay(days[-1], newest)))


if __name__ == "__main__":
    main()
