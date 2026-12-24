"""Keeps the paper_cheap folder between GitHub runs, in the release `paper-cheap-state` (newest 4 copies). Middle prices go to `paper-cheap-prices`.

restore <dir>   fetch the newest copy; starts empty only when the release does not exist yet
save <dir>      upload a new copy, and this run's middle prices"""
import json, os, subprocess, sys, tarfile, tempfile, time
from pathlib import Path

STATE, PRICES = "paper-cheap-state", "paper-cheap-prices"
FILES = ["state.json", "trades.jsonl", "random.jsonl", "signals.jsonl", "checks.jsonl", "errors.jsonl", "balance.csv", "markets.json"]   # state first: later log rows are trimmed


def gh(*a):
    for i in range(5):
        r = subprocess.run(["gh", *a], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
        print("gh", a[:3], r.stderr.strip()[:300], flush=True)
        time.sleep(5 * (i + 1))
    raise SystemExit(f"gh {a[0]} {a[1]} failed")                             # never start from zero because of a network error


def copies(tag):
    if tag not in [r["tagName"] for r in json.loads(gh("release", "list", "--limit", "500", "--json", "tagName"))]:
        return None
    return sorted(a["name"] for a in json.loads(gh("release", "view", tag, "--json", "assets"))["assets"] if a["state"] == "uploaded" and a["name"].startswith("state-"))


def pack(d, target):
    with tempfile.TemporaryDirectory() as t, tarfile.open(target, "w:gz") as f:
        for n in FILES:
            if (d / n).exists():
                b = (d / n).read_bytes()
                (Path(t) / n).write_bytes(b if n.endswith(".json") else b[: b.rfind(b"\n") + 1])    # whole lines only
                f.add(Path(t) / n, n)


def unpack(source, d):
    d.mkdir(parents=True, exist_ok=True)
    with tarfile.open(source) as f:
        f.extractall(d, filter="data")


def restore(d):
    have = copies(STATE)
    if have is None:
        print("no saved copy yet: first start")
        return
    if not have:
        raise SystemExit("the release exists but has no copy: stop, do not start from zero")
    with tempfile.TemporaryDirectory() as t:
        gh("release", "download", STATE, "-p", have[-1], "-D", t)
        unpack(Path(t) / have[-1], d)
    print("restored", have[-1])


def save(d):
    have = copies(STATE)
    name = time.strftime("state-%Y%m%dT%H%M%SZ.tar.gz", time.gmtime())
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        pack(d, t / name)
        if have is None:                                                     # the release starts with its first copy, never empty
            gh("release", "create", STATE, str(t / name), "--title", "paper-cheap working files", "--notes", "Paper test. No real orders.", "--latest=false")
        else:
            gh("release", "upload", STATE, str(t / name), "--clobber")
        for old in (have or [])[:-3]:
            gh("release", "delete-asset", STATE, old, "-y")
        if copies(PRICES) is None:
            gh("release", "create", PRICES, "--title", "paper-cheap middle prices", "--notes", "Best buy and sell offer of every level, once a minute.", "--latest=false")
        for f in sorted((d / "mids").glob("*.jsonl.gz")):
            x = t / f"{f.name.split('.')[0]}-{os.environ.get('GITHUB_RUN_ID', 'local')}.jsonl.gz"
            x.write_bytes(f.read_bytes())
            gh("release", "upload", PRICES, str(x), "--clobber")
    print("saved", name, flush=True)


if __name__ == "__main__":
    {"restore": restore, "save": save}[sys.argv[1]](Path(sys.argv[2]))
