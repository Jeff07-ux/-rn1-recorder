"""Keeps the paper results of rustbot between GitHub runs, in the release `rustbot-state` (newest 4 copies).

restore <dir>  fetch the newest copy; the seed folder is used only when the release has no copy yet
save <dir>     upload a new copy
reports <dir>  write rustbot_results/: all buys, and the buys made on GitHub only
"""
import gzip, json, os, pathlib, shutil, subprocess, sys, tarfile, tempfile, time

HERE = pathlib.Path(__file__).resolve().parent
TAG, FILES = "rustbot-state", ["live_buys.jsonl", "live_settled.jsonl", "fast_buys.jsonl", "fast_settled.jsonl"]


def gh(*a):
    for i in range(5):
        r = subprocess.run(["gh", *a], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
        print("gh", a[:3], r.stderr.strip()[:300], flush=True)
        time.sleep(5 * (i + 1))
    raise SystemExit(f"gh {a[0]} {a[1]} failed")  # never fall back to the seed because of a network error


def copies():
    if TAG not in [r["tagName"] for r in json.loads(gh("release", "list", "--limit", "500", "--json", "tagName"))]:
        return None
    names = [a["name"] for a in json.loads(gh("release", "view", TAG, "--json", "assets"))["assets"] if a["state"] == "uploaded"]
    return sorted(n for n in names if n.startswith("state-"))


def whole_lines(src, dst):
    b = src.read_bytes() if src.exists() else b""
    dst.write_bytes(b[: b.rfind(b"\n") + 1])  # a bot may be in the middle of a line


def restore(d):
    d.mkdir(parents=True, exist_ok=True)
    have = copies()
    if have:
        with tempfile.TemporaryDirectory() as t:
            gh("release", "download", TAG, "-p", have[-1], "-D", t)
            with tarfile.open(pathlib.Path(t) / have[-1]) as f:
                f.extractall(d, filter="data")
        print("restored", have[-1])
    else:
        for n in FILES:
            (d / n).write_bytes(gzip.decompress((HERE / "seed" / (n + ".gz")).read_bytes()))
        print("started from the seed")
    with tarfile.open(HERE / "seed" / "wx.tar.gz") as f:
        f.extractall(d, filter="data")
    for n in FILES:
        print(n, sum(1 for _ in open(d / n, "rb")), "lines")


def save(d):
    have = copies()
    if have is None:
        gh("release", "create", TAG, "--title", "rustbot paper results", "--notes", "Working files of the paper test. No real orders.", "--latest=false")
        have = []
    name = time.strftime("state-%Y%m%dT%H%M%SZ.tar.gz", time.gmtime())
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        with tarfile.open(t / name, "w:gz") as f:
            for n in FILES:
                whole_lines(d / n, t / n)
                f.add(t / n, n)
        gh("release", "upload", TAG, str(t / name))
    for old in have[:-3]:
        gh("release", "delete-asset", TAG, old, "-y")
    print("saved", name, flush=True)


def reports(d):
    out, exe = pathlib.Path("rustbot_results"), os.environ["RUSTBOT_EXE"]
    out.mkdir(exist_ok=True)
    cut = int((HERE / "seed" / "CUTOVER").read_text())
    for tag in ("ALL", "GITHUB_ONLY"):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            for n in FILES:
                whole_lines(d / n, t / n)
                if tag != "ALL" and "buys" in n:
                    keep = [l for l in open(t / n, encoding="utf-8") if json.loads(l)["t"] >= cut]
                    (t / n).write_text("".join(keep), encoding="utf-8")
            for c in ("live-report", "fast-report"):
                subprocess.run([exe, c], env={**os.environ, "RUSTBOT_DATA": str(t)}, check=True, stdout=subprocess.DEVNULL)
            for n in ("LIVE_REPORT.md", "FAST_REPORT.md"):
                shutil.copy(t / n, out / f"{tag}_{n}")


if __name__ == "__main__":
    {"restore": restore, "save": save, "reports": reports}[sys.argv[1]](pathlib.Path(sys.argv[2]))
