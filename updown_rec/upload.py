"""Put finished hours on GitHub: one Parquet file per hour and stream, release `<prefix>-YYYYMMDD`. `--all` also sends the unfinished hour.

A part file is removed only after its hour is uploaded. The run number stays in the name, so two runs never overwrite each other.
"""
import os
import re
import subprocess
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pyarrow.parquet as pq

NAME = re.compile(r"^(\d\d)_([a-z]+)_([a-z0-9]+)_(\d{5})\.parquet$")


def groups(root: Path, now: float, everything: bool) -> dict:
    out = defaultdict(list)
    for f in sorted(root.glob("*/*.parquet")):
        m = NAME.match(f.name)
        if m:
            end = datetime.strptime(f.parent.name + m[1], "%Y%m%d%H").replace(tzinfo=timezone.utc).timestamp() + 3600
            if everything or now > end + 120:                    # the last minute of the hour is written up to a minute later
                out[f.parent.name, m[1], m[2], m[3]].append(f)
    return out


def merge(parts: list[Path], out: Path) -> None:
    w = None
    for p in parts:
        t = pq.read_table(p)
        w = w or pq.ParquetWriter(out, t.schema, compression="zstd", compression_level=9)
        w.write_table(t)
    w.close()
    if pq.read_metadata(out).num_rows != sum(pq.read_metadata(p).num_rows for p in parts):
        raise RuntimeError(f"rows lost in {out}")


def gh(*a: str) -> bool:
    r = subprocess.run(["gh", *a], capture_output=True, text=True)
    if r.returncode:
        print("gh", a[1], r.stderr.strip()[:200], flush=True)
    return r.returncode == 0


def main(root: Path, prefix: str, everything: bool) -> int:
    bad = 0
    for (day, hh, stream, run), parts in sorted(groups(root, time.time(), everything).items()):
        out, tag = Path(f"{prefix}_{day}_{hh}_{stream}_{run}.parquet"), f"{prefix}-{day}"
        if everything:                                            # a later upload of the same hour must not replace this one
            out = out.with_name(out.stem + f"_{parts[0].stem[-5:]}.parquet")
        merge(parts, out)
        if not gh("release", "view", tag):
            gh("release", "create", tag, "--title", f"Recordings {day} ({prefix})", "--notes", "Order books, trades and prices of crypto Up/Down markets, one file per hour and stream.")
        ok = any(gh("release", "upload", tag, str(out), "--clobber") or time.sleep(10 * (i + 1)) for i in range(3))
        print(f"{datetime.now(timezone.utc):%H:%M:%S} {out.name} {out.stat().st_size / 1e6:.1f} MB {'ok' if ok else 'FAILED'}", flush=True)
        out.unlink()
        if ok:
            for p in parts:
                p.unlink()
        bad += not ok
    return bad


if __name__ == "__main__":
    sys.exit(min(1, main(Path(sys.argv[1]), sys.argv[2], "--all" in sys.argv)))
