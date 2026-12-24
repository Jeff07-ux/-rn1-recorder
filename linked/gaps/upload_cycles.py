"""Uploads finished recording cycles to a GitHub release (one tar.gz per cycle). Runs inside GitHub Actions only.
python -m gaps.upload_cycles DIR [--all]     --all also takes the last cycle and the gap summary, after the recorder has stopped."""
import os
import subprocess
import sys
import tarfile
from pathlib import Path


def ready(root, done, everything):
    """Cycles not uploaded yet. The newest one is still being written while the recorder runs."""
    c = sorted(x for x in Path(root).glob("c_*") if x.is_dir())
    return [x for x in (c if everything else c[:-1]) if x.name not in done]


def send(file, day):
    tag = f"rwl-{day}"
    if subprocess.run(["gh", "release", "view", tag], capture_output=True).returncode:
        subprocess.run(["gh", "release", "create", tag, "--title", f"Linked markets {day}", "--notes", "Order books of linked market pairs, read only."], capture_output=True)
    r = subprocess.run(["gh", "release", "upload", tag, str(file), "--clobber"], capture_output=True, text=True)
    print(f"upload {file.name} {file.stat().st_size / 1e6:.1f} MB", "ok" if r.returncode == 0 else "FAILED " + r.stderr[-200:], flush=True)
    return r.returncode == 0


def main(root, everything):
    root, run, bad = Path(root), os.environ.get("GITHUB_RUN_ID", "local"), 0
    list_ = root / "uploaded.txt"
    done = set(list_.read_text().split()) if list_.exists() else set()
    for c in ready(root, done, everything):
        f = root / f"{c.name}_{run}.tar.gz"
        with tarfile.open(f, "w:gz", compresslevel=3) as t:
            t.add(c, arcname=c.name)
        if send(f, c.name[2:10]):
            done.add(c.name)
            list_.write_text("\n".join(sorted(done)))
        else:
            bad = 1
        f.unlink()
    g = root / "gaps.parquet"
    if everything and g.exists():
        f = g.rename(root / f"gaps_{run}.parquet")
        bad |= not send(f, sorted(x.name for x in root.glob("c_*"))[0][2:10])
    return int(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--all" in sys.argv))
