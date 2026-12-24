"""Crash-safe storage: minute parquet parts for books (merged hourly) and gzip JSON lines for the rest."""
from __future__ import annotations

import gzip
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import orjson
import pyarrow as pa
import pyarrow.parquet as pq

from .hub import TRADE

SCHEMA = pa.schema([("rt", pa.float64()), ("ts_ms", pa.int64()), ("tok", pa.int32()), ("kind", pa.int8()),
                    ("side", pa.int8()), ("price", pa.float64()), ("size", pa.float64()), ("seq", pa.int64())])


def _day_hour(t: float) -> tuple[str, str]:
    d = datetime.fromtimestamp(t, timezone.utc)
    return f"{d:%Y%m%d}", f"{d:%H}"


class BookWriter:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.assets = self.root / "assets.jsonl"
        self.ids: dict[str, int] = {}
        if self.assets.exists():
            for line in self.assets.read_text(encoding="utf8").splitlines():
                try:
                    r = json.loads(line)
                    self.ids[r["token"]] = r["id"]
                except ValueError:          # a line cut by a crash
                    continue
        self.buf: list[tuple] = []
        self.hour: int | None = None
        self.rows = self.parts = 0
        self.paused = False

    def asset_id(self, tok: str) -> int:
        i = self.ids.get(tok)
        if i is None:
            i = self.ids[tok] = max(self.ids.values(), default=-1) + 1
            with self.assets.open("a", encoding="utf8") as f:
                f.write(json.dumps({"id": i, "token": tok}) + "\n")
        return i

    def level(self, rt, ts, tok, kind, side, price, size, seq) -> None:
        if self.paused:
            return
        h = int(rt // 3600)
        if self.hour is not None and h != self.hour:
            self.flush()
        self.hour = h
        self.buf.append((rt, ts, self.asset_id(tok), kind, side, price, size, seq))

    def trade(self, rt, ts, tok, side, price, size) -> None:
        self.level(rt, ts, tok, TRADE, side, price, size, 0)

    def take(self) -> list[tuple]:
        """Detach the buffer (call in the event loop); write_part may then run in a thread."""
        buf, self.buf = self.buf, []
        return buf

    def flush(self) -> None:
        self.write_part(self.take())

    def write_part(self, buf: list[tuple]) -> None:
        if not buf:
            return
        day, hh = _day_hour(buf[0][0])
        d = self.root / day
        d.mkdir(parents=True, exist_ok=True)
        path = d / f"{hh}_book_{time.time_ns() // 1000}.parquet"
        table = pa.Table.from_arrays([pa.array(c, t.type) for c, t in zip(zip(*buf), SCHEMA)], schema=SCHEMA)
        _write(table, path)
        self.rows += len(buf)
        self.parts += 1


def _write(table: pa.Table, path: Path) -> None:
    tmp = path.with_suffix(".tmp")
    pq.write_table(table, tmp, compression="zstd", compression_level=6,
                   use_dictionary=["tok", "kind", "side", "price"],
                   column_encoding={"rt": "BYTE_STREAM_SPLIT", "ts_ms": "DELTA_BINARY_PACKED",
                                    "seq": "DELTA_BINARY_PACKED", "size": "BYTE_STREAM_SPLIT"})
    os.replace(tmp, path)


def compact_hour(day: Path, hh: str) -> Path | None:
    """Merge one finished hour's parts into <HH>_book.parquet; parts go only after a row-count check."""
    out = day / f"{hh}_book.parquet"
    parts = sorted(day.glob(f"{hh}_book_*.parquet"))
    if not parts:
        return out if out.exists() else None
    src = ([out] if out.exists() else []) + parts
    table = pa.concat_tables([pq.read_table(p) for p in src])
    _write(table, out)
    if pq.read_metadata(out).num_rows != table.num_rows:
        raise OSError(f"compaction of {out} lost rows")
    for p in parts:
        p.unlink()
    return out


class JsonlWriter:
    """<root>/<day>/<HH>_<stream>.jsonl.gz; every flush closes a gzip member, so a crash loses little."""

    def __init__(self, root: Path):
        self.root, self.buf, self.count = Path(root), {}, 0

    def write(self, stream: str, rt: float, data) -> None:
        self.buf.setdefault((*_day_hour(rt), stream), []).append(orjson.dumps({"rt": round(rt, 4), "d": data}))
        self.count += 1

    def flush(self) -> None:
        buf, self.buf = self.buf, {}
        for (day, hh, stream), lines in buf.items():
            p = self.root / day / f"{hh}_{stream}.jsonl.gz"
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("ab") as f:
                f.write(gzip.compress(b"\n".join(lines) + b"\n", 6))
