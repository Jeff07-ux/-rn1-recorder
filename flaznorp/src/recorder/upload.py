"""Send finished hours to GitHub Releases, then delete them from the runner (GitHub Actions only).

  python -m recorder.upload ROOT [--all]      --all also sends the current hour; use it once the recorder has stopped
One tar per hour and run, on release `flaz-<YYYYMMDD>`. Token numbers in the book files belong to one run, so every
tar carries that run's assets.jsonl. An hour is deleted only after its upload succeeded.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tarfile
import time
from pathlib import Path


def finished(root: Path, now: float, everything: bool = False) -> list[str]:
    hours: dict[str, list[Path]] = {}
    for p in root.glob("[0-9]*/[0-9][0-9]_*"):
        hours.setdefault(f"{p.parent.name}_{p.name[:2]}", []).append(p)
    if everything:
        return sorted(hours)
    open_hour = time.strftime("%Y%m%d_%H", time.gmtime(now - 240))      # an hour stays open 4 minutes longer
    return sorted(h for h, ps in hours.items() if h < open_hour and not any(
        p.name[2:].startswith("_book_") or p.suffix == ".tmp" for p in ps))


def files_of(root: Path, hour: str) -> list[Path]:
    day, hh = hour.split("_")
    return sorted(p for p in (root / day).glob(f"{hh}_*") if p.suffix != ".tmp")


def pack(root: Path, hour: str, run: str, out: Path) -> Path:
    with tarfile.open(out, "w") as t:
        for p in files_of(root, hour):
            t.add(p, arcname=f"{run}/{p.parent.name}/{p.name}")
        if (root / "assets.jsonl").exists():
            t.add(root / "assets.jsonl", arcname=f"{run}/assets.jsonl")
    return out


def gh(*args: str) -> bool:
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if r.returncode:
        print("gh", args[1], "failed:", r.stderr.strip()[-300:], flush=True)
    return r.returncode == 0


def main() -> None:
    root, everything = Path(sys.argv[1]), "--all" in sys.argv
    run = os.environ.get("GITHUB_RUN_ID", "local")
    failed = 0
    for hour in finished(root, time.time(), everything):
        files = files_of(root, hour)
        out = pack(root, hour, run, Path(f"flaz_{hour}_{run}.tar"))
        tag, size = "flaz-" + hour[:8], out.stat().st_size / 1e6
        if subprocess.run(["gh", "release", "view", tag], capture_output=True).returncode:
            gh("release", "create", tag, "--title", f"Flaznorp study recordings {hour[:8]}", "--notes",
               "Read-only market recordings: one tar per hour and run (order books, scores, public fills).")
        ok = any(gh("release", "upload", tag, str(out), "--clobber") or time.sleep(10) for _ in range(3))
        print(f"{hour}: {size:.1f} MB {'sent' if ok else 'NOT sent, kept'}", flush=True)
        out.unlink()
        failed += not ok
        if ok:
            for p in files:
                p.unlink()
    sys.exit(1 if failed and everything else 0)


if __name__ == "__main__":
    main()
