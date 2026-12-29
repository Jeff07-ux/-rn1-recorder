"""Replays accounts from 25 December 2026 14:00 UTC with their own frozen rules and publishes each result when it is ready. No orders, no keys. judge.py <parallel> <account> ... | judge.py edge"""
import os, re, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(os.environ["JUDGE_HOME"]); PUSH = os.getenv("RESULTS_DIR"); lock = threading.Lock(); here = Path(__file__).parent
def settings(a):
    for st in re.split(r"\n      - name: ", (H / "main/.github/workflows/paper-rewards.yml").read_text(encoding="utf8"))[1:]:
        e = {m[1]: m[2].strip() for m in re.finditer(r"^          (PAPER_[A-Z_]+): (.*)$", st, re.M)}
        if e.get("PAPER_DIR") == a: return {k: (v[1:-1] if v[:1] in "\"'" else v) for k, v in e.items()}
    raise SystemExit("no settings for " + a)
def publish(n):
    if not PUSH: return
    with lock:
        o = Path(PUSH) / "cautious"; o.mkdir(exist_ok=True); [shutil.copy(f, o) for f in (H / "results").glob(f"{n}*")]; g = lambda *a, c=True: subprocess.run(("git", "-C", PUSH) + a, check=c).returncode; g("add", "-A"); g("commit", "-q", "-m", f"result: {n}")
        for _ in range(8):
            if not g("pull", "-q", "--rebase", "origin", "rewards-judge-results", c=False) and not g("push", "-q", "origin", "HEAD:rewards-judge-results", c=False): return
            time.sleep(5)
def verdict(n): subprocess.run([sys.executable, str(here / "verdict.py"), n], check=True); publish(n)
def one(a):
    t = time.time(); e = settings(a); start = e.pop("PAPER_START_AFTER", None); out = H / "out" / a; shutil.rmtree(out, ignore_errors=True); shutil.copytree(H / "start" / a, out); e.pop("PAPER_RANK_FROM", None)
    env = {**os.environ, **e, "PAPER_CASH_LIMIT": "1", "PAPER_DIR": str(out), "PAPER_REC_DIR": str(H / "rec"), "RN1_ROOT": str(H / "main"), "PYTHONUTF8": "1", **({} if a == "paper" else {"PAPER_RANK_FROM": str(H / "main/paper")})}
    r = subprocess.run([sys.executable, "-W", "ignore", "-c", f"import judge_hook; judge_hook.go({start!r})"], cwd=H / "main", env=env, capture_output=True, text=True)
    if r.returncode: print(a, "FAILED\n", r.stdout[-1500:], r.stderr[-3000:], flush=True); return a
    print(f"{a} replayed in {time.time() - t:.0f} s", flush=True); verdict(a)
def edge():
    out = H / "out"; out.mkdir(exist_ok=True)
    for a in ("paper_edge", "paper_edge10_500", "paper_edge10_wide_2k"): shutil.rmtree(out / a, ignore_errors=True); shutil.copytree(H / "start" / a, out / a)
    subprocess.run([sys.executable, "-W", "ignore", "paper_edge.py", "--out", str(out), "--work", str(H / "edge_work"), "--max", "200"], cwd=H / "main", env={**os.environ, "RN1_ROOT": str(H / "main")}, check=True); verdict("paper_edge10_500"); verdict("paper_edge10_wide_2k")
if __name__ == "__main__":
    if sys.argv[1] == "edge": edge()
    else:
        with ThreadPoolExecutor(int(sys.argv[1])) as p: bad = [x for x in p.map(one, sys.argv[2:]) if x]
        sys.exit(bool(bad))
