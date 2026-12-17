"""Upload each finished hour of recording to a GitHub Release while the recorder keeps running.

Hour H counts as finished once the clock is past H:02 (files rotate hourly and flush every 30 s).
Each hour goes up as one tar file named rec_<YYYYMMDD>_<HH>_<run id>.tar on the release
`rec-<YYYYMMDD>`, so overlapping chained runs never overwrite each other.
Usage: python upload_hours.py [--all]   (--all also uploads the current, unfinished hour)
"""
import os
import subprocess
import sys
import tarfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("data/recorder")
DONE = Path("data/state/uploaded_hours.txt")
RUN = os.environ.get("GITHUB_RUN_ID", "local")
PREFIX = os.environ.get("REC_TAG_PREFIX", "rec")


def sh(*args: str) -> int:
    return subprocess.run(args, capture_output=True, text=True).returncode


def main(include_current: bool) -> None:
    DONE.parent.mkdir(parents=True, exist_ok=True)
    done = set(DONE.read_text().split()) if DONE.exists() else set()
    now = datetime.now(timezone.utc)
    cur = now.strftime("%Y%m%d_%H")
    hours = {}
    for f in ROOT.glob("*/*_*"):
        if f.suffix == ".tmp":
            continue
        key = f"{f.parent.name}_{f.name[:2]}"
        hours.setdefault(key, []).append(f)
    for key in sorted(hours):
        if key in done:
            continue
        prev = datetime.fromtimestamp(now.timestamp() - 3600, timezone.utc).strftime("%Y%m%d_%H")
        if not include_current and (key >= cur or (key == prev and now.minute < 2)):
            continue
        day = key[:8]
        out = Path(f"{PREFIX}_{key}_{RUN}.tar")
        with tarfile.open(out, "w") as t:
            for f in sorted(hours[key]):
                t.add(f, arcname=f"recorder/{f.parent.name}/{f.name}")
            if (ROOT / "assets.jsonl").exists():
                t.add(ROOT / "assets.jsonl", arcname=f"recorder/assets_{RUN}.jsonl")
        tag = f"{PREFIX}-{day}"
        if sh("gh", "release", "view", tag) != 0:
            sh("gh", "release", "create", tag, "--title", f"Recordings {day} ({PREFIX})",
               "--notes", "Hourly order-book recordings (tar of parquet + jsonl.gz).")
        rc = sh("gh", "release", "upload", tag, str(out), "--clobber")
        print(f"[{datetime.now(timezone.utc):%H:%M:%S}] upload {out.name} ({out.stat().st_size / 1e6:.1f} MB): "
              f"{'ok' if rc == 0 else 'FAILED'}", flush=True)
        out.unlink()
        if rc == 0 and key != cur:
            done.add(key)
            DONE.write_text("\n".join(sorted(done)))


if __name__ == "__main__":
    main("--all" in sys.argv)
