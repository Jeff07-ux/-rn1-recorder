"""Hourly paper step for the near-0/1 accounts (2026-12-22, run by .github/workflows/paper-edge.yml). No real orders, no secrets.

Both accounts follow the pilot1 rules (100 shares a side, 1 tick behind the best, cash limit, stop adding at 50% of the bankroll, big-trade
pull at $5,000) but only pick markets whose price was within 10c of 0 or 1 just before the hour, with no pool-size floor:
  paper_edge10_500       $500, markets of the big-pool recorder (releases rwd-*)
  paper_edge10_wide_2k   $2,000, the same plus the small pools of $4-20 a day (releases rws-*)
For every finished hour: download both recordings, keep the markets within 15c of 0 / 1 and the held ones, rank them by reward per $ (used
for the NEXT hour's choice), then replay the hour for both accounts. An hour waits up to 4 h for its small-pool file, then runs without it.
Usage: python paper_edge.py [--work DIR] [--out DIR] [--start YYYYMMDDHH] [--max N]"""
import argparse, csv, gzip, json, os, shutil, subprocess, sys, tarfile, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
import requests

from rn1bot.bookfills import REPO, load
from rn1bot.http import DATA_API, Http
from rn1bot.mmsim import simulate
from rn1bot.paper_rewards import LIVE_DATA, VARIANTS, _ranking

ROOT = Path(__file__).resolve().parent
NEAR, KEEP, WAIT_H = 0.10, 0.15, 4
ACCOUNTS = [("paper_edge10_500", "big", 500), ("paper_edge10_wide_2k", "wide", 2000)]


def start_of(key: str) -> datetime:
    return datetime.strptime(key, "%Y%m%d%H").replace(tzinfo=timezone.utc)


def assets() -> dict:
    """{hour key: {"rwd": [(name, url)], "rws": [...]}} from the releases of the last days."""
    head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.getenv("GITHUB_TOKEN") else {}
    out: dict = {}
    r = requests.get(f"https://api.github.com/repos/{REPO}/releases", params={"per_page": 50}, headers=head, timeout=60)
    r.raise_for_status()
    for rel in r.json():
        for a in rel["assets"]:
            p = a["name"].removesuffix(".tar").split("_")
            if a["name"].endswith(".tar") and len(p) == 4 and p[0] in ("rwd", "rws"):
                out.setdefault(p[1] + p[2], {}).setdefault(p[0], []).append((a["name"], a["browser_download_url"]))
    return out


def get(job, work: Path) -> Path:
    name, url = job
    dst = work / "src" / name[:-4]
    t = work / name
    for i in range(3):
        try:
            with requests.get(url, stream=True, timeout=120) as q:
                q.raise_for_status()
                with open(t, "wb") as f:
                    for c in q.iter_content(1 << 20):
                        f.write(c)
            break
        except requests.RequestException:
            if i == 2:
                raise
            time.sleep(5)
    with tarfile.open(t) as z:
        z.extractall(dst, filter="data")
    t.unlink()
    return dst / "recorder"


def held(out: Path) -> set:
    s = set()
    for name, _, _ in ACCOUNTS:
        for f in (out / name).glob("bankroll_*/state.json"):
            s |= set(json.loads(f.read_text())["pos"])
    return s


def near_edge(tokens: list, s: int) -> dict:
    """token -> distance of its last finished 5-minute price before s (unix seconds) from 0 or 1; no price in 2 h: left out."""
    h = Http()

    def px(t):
        try:
            d = h.get(DATA_API + "/v2/prices-history", {"token_id": t, "start": s - 7200, "end": s, "bucket_seconds": 300,
                                                         "limit": 1000}, limiter="prices")["data"]
        except Exception:
            return t, None
        v = sorted((z["timestamp"], float(z["price"])) for z in d if z["timestamp"] <= s - 300)
        return t, (min(v[-1][1], 1 - v[-1][1]) if v else float("nan"))
    with ThreadPoolExecutor(12) as ex:
        r = dict(ex.map(px, tokens))
    bad = sum(v is None for v in r.values())
    if bad > 0.2 * len(tokens):
        raise SystemExit(f"price history failed for {bad} of {len(tokens)} markets; the hour stays open for the next run")
    return {t: v for t, v in r.items() if v is not None and v == v}


def build(key: str, jobs: dict, work: Path, keep_held: set) -> dict:
    """Merge the hour's recordings into work/rec/<key>/recorder; returns the hour's market lists."""
    day, hh = key[:8], key[8:]
    pick, markets = {}, {}
    for fam in ("rwd", "rws"):
        if not jobs.get(fam):
            continue
        with ThreadPoolExecutor(3) as ex:
            roots = list(ex.map(lambda j: get(j, work), jobs[fam]))
        files = {r: sorted(r.glob(f"{day}/{hh}_book_*.parquet")) for r in roots}
        root = max(roots, key=lambda r: len(files[r]))        # a recorder hand-over splits an hour: take the longest part
        pick[fam] = (root, files[root])
        for f in root.glob(f"{day}/{hh}_markets.jsonl.gz"):
            with gzip.open(f, "rt", encoding="utf-8") as g:
                for line in g:
                    m = json.loads(line)
                    if m.get("tokens") and markets.get(m["condition_id"], (fam,))[0] == fam:
                        markets[m["condition_id"]] = (fam, m)
    ms = {m["tokens"][0]: (fam, m) for fam, m in markets.values()}
    cand = [t for t, (_, m) in ms.items() if not LIVE_DATA.search(f"{m.get('question')} {m.get('event_slug')}")]
    dist = near_edge(cand, int(start_of(key).timestamp()))
    keep = {t for t, d in dist.items() if d < KEEP} | (keep_held & set(ms))
    o = work / "rec" / key / "recorder"
    (o / day).mkdir(parents=True)
    parts, names, off = [], [], 0
    for fam, (root, files) in pick.items():
        want = {x for t in keep if ms[t][0] == fam for x in ms[t][1]["tokens"]}
        ids = {}
        for f in root.glob("assets*.jsonl"):
            with f.open(encoding="utf-8") as g:
                for line in g:
                    x = json.loads(line)
                    if x["token_id"] in want:
                        ids[x["tok"]] = x["token_id"]
        for f in files if ids else ():
            t = pq.read_table(f, filters=[("tok", "in", list(ids))])
            parts.append(t.set_column(t.schema.get_field_index("tok"), "tok", pa.array(t["tok"].to_numpy() + off, pa.int32())))
        names += [{"tok": a + off, "token_id": b} for a, b in ids.items()]
        off += 1_000_000
    t = pa.concat_tables(parts)
    pq.write_table(t.take(pc.sort_indices(t, sort_keys=[("rt", "ascending")])), o / day / f"{hh}_book_00000.parquet")
    (o / "assets.jsonl").write_text("\n".join(json.dumps(a) for a in names))
    with gzip.open(o / day / f"{hh}_markets.jsonl.gz", "wt", encoding="utf-8") as g:
        g.write("\n".join(json.dumps(ms[t][1]) for t in keep))
    shutil.rmtree(work / "src")
    return {"only": sorted(t for t, d in dist.items() if d < NEAR), "big": {t for t in ms if ms[t][0] == "rwd"},
            "row": [key, len(cand), len(dist), sum(d < NEAR for d in dist.values()),
                    sum(d < NEAR and ms[t][0] == "rwd" for t, d in dist.items()), len(keep),
                    len(pick["rwd"][1]), len(pick["rws"][1]) if "rws" in pick else 0]}


def hour(key: str, jobs: dict, work: Path, out: Path) -> None:
    t0 = time.time()
    shutil.rmtree(work, ignore_errors=True)
    (work / "src").mkdir(parents=True)
    h = build(key, jobs, work, held(out))
    k, tag = f"{key[:8]}/{key[8:]}", f"{key}:{key[:8]}/{key[8:]}"
    (work / "only.json").write_text(json.dumps({k: h["only"]}))
    res, _ = simulate(load(work / "rec" / key / "recorder", only=k, extras=False), VARIANTS["base"])
    rank = _ranking(res)
    for fam, r in (("wide", rank), ("big", {t: v for t, v in rank.items() if t in h["big"]})):
        (work / fam).mkdir()
        (work / fam / "ranking_hist.json").write_text(json.dumps({tag: r}))
    for name, fam, bank in ACCOUNTS:
        env = {**os.environ, "RN1_ROOT": str(ROOT), "PYTHONHASHSEED": "0", "PAPER_REC_DIR": str(work / "rec"), "PAPER_DIR": str(out / name),
               "PAPER_VARIANT": "ev_cap300_cl400_safe", "PAPER_BANKROLL": str(bank), "PAPER_MIN_RATE": "0", "PAPER_CASH_LIMIT": "1",
               "PAPER_EXIT_UNREC_H": "2", "PAPER_RANK_FROM": str(work / fam), "PAPER_ONLY_FILE": str(work / "only.json"),
               "PAPER_SET": f"guard_usd={bank // 2};stop_add=true;exit_ticks=1;big_usd=5000"}
        subprocess.run([sys.executable, "-c", "from rn1bot.paper_rewards import run; run()"], cwd=ROOT, env=env, check=True)
        (out / name / "ranking_hist.json").unlink(missing_ok=True)     # ranking.json is enough for the next hour
    f = out / "paper_edge" / "hours.csv"
    f.parent.mkdir(parents=True, exist_ok=True)
    new = not f.exists()
    with f.open("a", newline="") as g:
        w = csv.writer(g)
        if new:
            w.writerow("hour,candidates,priced,near,near_big,kept,big_minutes,small_minutes".split(","))
        w.writerow(h["row"])
    print(f"{key} done in {time.time() - t0:.0f} s: {h['row'][1:]}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=str(ROOT / "data" / "edge_work"))
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--start", default="2026122202", help="first hour: it only builds the ranking, trading starts the hour after")
    ap.add_argument("--max", type=int, default=6)
    a = ap.parse_args()
    work, out = Path(a.work).resolve(), Path(a.out).resolve()
    f = out / "paper_edge" / "hours.csv"
    last = f.read_text().strip().split("\n")[-1].split(",")[0] if f.exists() else ""
    A, now, n = assets(), datetime.now(timezone.utc), 0
    for key in sorted(k for k in A if k >= a.start and k > last and A[k].get("rwd")):
        age = now - start_of(key)
        if n >= a.max or age < timedelta(hours=1, minutes=13) or (not A[key].get("rws") and age < timedelta(hours=1 + WAIT_H)):
            break
        hour(key, A[key], work, out)
        n += 1
    shutil.rmtree(work, ignore_errors=True)
    print(f"{n} hours replayed", flush=True)


if __name__ == "__main__":
    main()
