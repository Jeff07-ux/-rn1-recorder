"""Prepares the recalculation on a fresh machine: replay code and official results of one fixed commit, account states of 25 December, recordings.
setup.py rwd | edge   (edge: paper_edge.py downloads its own hours)"""
import gzip, hashlib, json, os, shutil, subprocess, sys, tarfile, time, urllib.request as u
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
H = Path(os.environ["JUDGE_HOME"]); MAIN, START, REPO = os.environ["MAIN_SHA"], os.environ["START_SHA"], "Jeff07-ux/-rn1-recorder"
FROM, TO = os.getenv("JUDGE_FROM", "20261225_14"), os.getenv("JUDGE_TO", "20261229_02")
def sh(*a): subprocess.run(a, check=True, cwd=H)
def releases(p):
    h = {"User-Agent": "judge", **({"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]} if os.getenv("GITHUB_TOKEN") else {})}; A = []
    for d in (range(int(FROM[6:8]), int(TO[6:8]) + 1) if p == "rwd" else range(25, 30)): A += json.load(u.urlopen(u.Request(f"https://api.github.com/repos/{REPO}/releases/tags/{p}-202612{d}", headers=h), timeout=60))["assets"]
    return sorted((a for a in A if a["name"].endswith(".tar") and (p != "rwd" or FROM <= a["name"].split("_", 1)[1][:11] <= TO)), key=lambda a: a["name"])
def grab(a, d):
    f = d / a["name"]
    for _ in range(4):
        try:
            with u.urlopen(a["browser_download_url"], timeout=120) as r, open(f, "wb") as o: shutil.copyfileobj(r, o, 1 << 20)
            with open(f, "rb") as q: h = hashlib.file_digest(q, "sha256").hexdigest()
            if f.stat().st_size == a["size"] and a["digest"] == "sha256:" + h: return f
        except OSError as e: print("again", a["name"], e, flush=True)
        time.sleep(5)
    raise SystemExit("wrong file " + a["name"])
def patch(p, a, b):
    s = p.read_text(encoding="utf8"); assert s.count(a) == 1, (p.name, s.count(a)); p.write_text(s.replace(a, b), encoding="utf8", newline="\n")
def main(kind):
    for sha, d in ((MAIN, "main"), (START, "start")):
        shutil.rmtree(H / d, ignore_errors=True); (H / d).mkdir(parents=True); t = H / (d + ".tar"); sh("git", "-C", os.environ["REPO_DIR"], "archive", "-o", str(t), sha)
        with tarfile.open(t) as z: z.extractall(H / d, filter="data")
        t.unlink()
    mm = H / "main/rn1bot/mmsim.py"; a = "                    s.rw_pes += per_min * us / (us + pes)\n"
    patch(mm, a, a + "                    ACC(tid, s.next_sample, per_min, us, cen, pes)\n"); patch(mm, "\nTRADE_WIN_MS = 1500\n", "\nTRADE_WIN_MS = 1500\n\n\ndef ACC(*a):\n    pass\n\n")
    patch(H / "main/paper_edge.py", '"from rn1bot.paper_rewards import run; run()"', '"import judge_hook; judge_hook.go()"'); shutil.copy(Path(__file__).with_name("judge_hook.py"), H / "main")
    (H / "comp").mkdir(exist_ok=True); (H / "rec").mkdir(exist_ok=True)
    def numbers(a):
        f = grab(a, H / "comp"); R = []
        with tarfile.open(f) as t:
            for m in t.getmembers():
                if m.name.endswith("_comp.json.gz"): j = json.loads(gzip.decompress(t.extractfile(m).read())); R += [(int(j["t"]), r[1], float("nan") if r[2] is None else float(r[2]), float(r[3])) for r in j["rows"]]
        f.unlink(); return R
    A = releases("comp")
    with ThreadPoolExecutor(6) as e: R = [x for r in e.map(numbers, A) for x in r]
    d = pd.DataFrame(R, columns=["t", "token", "comp", "rate"]).drop_duplicates(["t", "token"]).sort_values(["token", "t"]).reset_index(drop=True); d.to_parquet(H / "comp/comp.parquet"); print("competition numbers: files", len(A), "snapshots", d.t.nunique(), "rows", len(d), flush=True)
    if kind != "rwd": return
    A = releases("rwd")
    with ThreadPoolExecutor(8) as e: F = list(e.map(lambda a: grab(a, H / "rec"), A))
    names = {}
    for f in F:                                             # each tar carries the token list of its run so far: join them
        run = H / "rec" / f.stem.split("_")[-1]
        with tarfile.open(f) as t: t.extractall(run, filter="data")
        for q in run.glob("**/assets*.jsonl"): names.setdefault(q, {}).update(dict.fromkeys(q.read_text().splitlines()))
        f.unlink()
    for q, L in names.items(): q.write_text("\n".join(L) + "\n")
    print("recordings", len(F), "bytes", sum(a["size"] for a in A), "all checksums right", flush=True)
if __name__ == "__main__": main(sys.argv[1])
