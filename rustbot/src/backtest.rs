//! Past-data test: download closed markets and their real trades, then score the rules.
use crate::{api::*, core::*};
use anyhow::Result;
use futures_util::{stream, StreamExt};
use serde::{Deserialize, Serialize};
use std::{collections::{BTreeMap, HashSet}, fs, io::{BufRead, BufReader, Write}, path::Path};

#[derive(Serialize, Deserialize)]
pub struct Tape { pub m: Market, pub from: i64, pub prints: Vec<Print> }

pub fn read<T: for<'a> Deserialize<'a>>(p: &Path) -> Vec<T> {
    fs::File::open(p).map(|f| BufReader::new(f).lines().map_while(|l| l.ok()).filter_map(|l| serde_json::from_str(&l).ok()).collect()).unwrap_or_default()
}

/// Every closed market whose scheduled end falls in the last `days` days (minus the newest two, still settling).
pub async fn markets(dir: &Path, days: i64, now: i64) -> Result<()> {
    let (http, lim) = (client()?, Limiter::per_sec(40.0));
    let last = now / 21600 * 21600 - 2 * 86400;
    let slots: Vec<i64> = (0..days * 4).map(|i| last - (i + 1) * 21600).collect();
    let res: Vec<Result<Vec<Market>>> = stream::iter(slots).map(|a| {
        let (http, lim) = (&http, &lim);
        async move {
            let (mut out, mut cur) = (vec![], None::<String>);
            loop {
                let mut q = vec![("closed", "true".into()), ("limit", "100".into()), ("volume_num_min", "1".into()), ("end_date_min", iso(a)), ("end_date_max", iso(a + 21599))];
                if let Some(c) = &cur { q.push(("after_cursor", c.clone())); }
                let v = get(http, lim, &format!("{GAMMA}/markets/keyset"), &q).await?;
                let ms = v["markets"].as_array().cloned().unwrap_or_default();
                out.extend(ms.iter().filter_map(parse_market));
                let next = v["next_cursor"].as_str().map(String::from);
                if ms.is_empty() || next.is_none() || next == cur { return Ok(out); }
                cur = next;
            }
        }
    }).buffer_unordered(16).collect().await;
    let (mut seen, mut failed) = (HashSet::new(), 0);
    let mut f = std::io::BufWriter::new(fs::File::create(dir.join("markets.jsonl"))?);
    for r in res {
        match r { Ok(v) => for m in v { if seen.insert(m.cond.clone()) { writeln!(f, "{}", serde_json::to_string(&m)?)?; } }, Err(e) => { failed += 1; eprintln!("{e}"); } }
    }
    println!("markets {} | failed time slots {failed}", seen.len());
    Ok(())
}

fn hash(s: &str) -> u64 { s.bytes().fold(0xcbf29ce484222325, |h, b| (h ^ b as u64).wrapping_mul(0x100000001b3)).wrapping_mul(0x9E3779B97F4A7C15) >> 8 }

/// Real trades for a random sample, at most `cap` markets per category. Resumes where it stopped.
pub async fn trades(dir: &Path, cap: usize) -> Result<()> {
    let mut by: BTreeMap<String, Vec<Market>> = BTreeMap::new();
    for m in read::<Market>(&dir.join("markets.jsonl")) { by.entry(m.cat.clone()).or_default().push(m); }
    let done: HashSet<String> = read::<Tape>(&dir.join("trades.jsonl")).into_iter().map(|t| t.m.cond).collect();
    let mut todo = vec![];
    for (c, mut v) in by { v.sort_by_key(|m| hash(&m.cond)); let n = v.len(); v.truncate(cap); println!("{c}: {n} markets, sample {}", v.len()); todo.extend(v); }
    todo.retain(|m| !done.contains(&m.cond));
    todo.sort_by_key(|m| hash(&m.cond));
    println!("to download {}", todo.len());
    let (http, lim) = (client()?, Limiter::per_sec(24.0));
    let mut f = std::io::BufWriter::new(fs::OpenOptions::new().create(true).append(true).open(dir.join("trades.jsonl"))?);
    let mut s = stream::iter(todo).map(|m| {
        let (http, lim) = (&http, &lim);
        async move {
            let (since, mut prints, mut cur, mut from) = (m.end - 7 * 86400, vec![], None::<String>, 0);
            for page in 0.. {
                let mut q = vec![("condition", m.cond.clone()), ("limit", "1000".into()), ("filter_type", "CASH".into()), ("filter_amount", "5".into())];
                if let Some(c) = &cur { q.push(("cursor", c.clone())); }
                let v = get(http, lim, &format!("{DATA}/v2/trades"), &q).await?;
                let rows: Vec<Print> = v["data"].as_array().map(|a| a.iter().filter_map(parse_print).collect()).unwrap_or_default();
                let oldest = rows.iter().map(|r| r.t).min().unwrap_or(0);
                prints.extend(rows);
                cur = v["pagination"]["next_cursor"].as_str().map(String::from);
                if v["pagination"]["has_more"].as_bool() != Some(true) || cur.is_none() || oldest < since { break; }
                if page >= 11 { from = oldest + 1; break; } // too busy: only the covered part is used
            }
            prints.retain(|p| p.t >= since);
            prints.sort_by_key(|p| p.t);
            Ok::<_, anyhow::Error>(Tape { m, from, prints })
        }
    }).buffer_unordered(14);
    let (mut ok, mut bad) = (0, 0);
    while let Some(r) = s.next().await {
        match r { Ok(t) => { ok += 1; writeln!(f, "{}", serde_json::to_string(&t)?)?; if ok % 1000 == 0 { f.flush()?; println!("{ok} done, {bad} failed"); } }, Err(e) => { bad += 1; if bad < 5 { eprintln!("{e}"); } } }
    }
    f.flush()?;
    println!("downloaded {ok}, failed {bad}");
    Ok(())
}

#[derive(Serialize, Deserialize)]
pub struct Checked { pub cond: String, pub seen: i64, pub p0: Option<f64> }

/// Run the real-world check at every past decision moment. Resumes where it stopped.
pub async fn checks(root: &Path, dir: &Path) -> Result<()> {
    let wx = crate::check::Weather::load(root, dir);
    println!("weather: {} cities, {} stations with reports", wx.city.len(), wx.obs.values().filter(|o| !o.is_empty()).count());
    let file = dir.join("checks.jsonl");
    let done: HashSet<(String, i64)> = read::<Checked>(&file).into_iter().map(|c| (c.cond, c.seen)).collect();
    let mut todo: BTreeMap<(String, i64), Market> = BTreeMap::new();
    for t in read::<Tape>(&dir.join("trades.jsonl")) {
        if crate::check::parse_claim(&t.m.q).is_none() { continue; }
        for e in taker_entries(&t.m, &t.prints, t.from).into_iter().chain(maker_entries(&t.m, &t.prints, t.from)) { todo.insert((t.m.cond.clone(), e.seen), t.m.clone()); }
    }
    todo.retain(|k, _| !done.contains(k));
    println!("decisions to check {}", todo.len());
    let (http, lim) = (client()?, Limiter::per_sec(40.0));
    let mut s = stream::iter(todo).map(|((cond, seen), m)| {
        let (http, lim, wx) = (&http, &lim, &wx);
        async move { crate::check::estimate(http, lim, wx, &m, seen).await.map(|p0| Checked { cond, seen, p0 }) }
    }).buffer_unordered(16);
    let mut f = std::io::BufWriter::new(fs::OpenOptions::new().create(true).append(true).open(file)?);
    let (mut ok, mut none, mut bad) = (0, 0, 0);
    while let Some(r) = s.next().await {
        match r { Ok(c) => { ok += 1; none += usize::from(c.p0.is_none()); writeln!(f, "{}", serde_json::to_string(&c)?)?; } Err(e) => { bad += 1; if bad < 5 { eprintln!("{e}"); } } }
    }
    f.flush()?;
    println!("checked {ok}, of which no answer {none}, failed {bad}");
    Ok(())
}

/// The check against the same buys without it, for the study part and the exam part.
pub fn check_table(all: &[Trade], cut: i64) -> String {
    let mut o = format!("\n### Real-world check (needs our own chance to beat the cost by {:.0}c)\n\n{HEAD}", crate::check::MARGIN * 100.0);
    for (part, exam) in [("STUDY", false), ("EXAM", true)] {
        if !exam && cut == 0 { continue; }
        for (name, f) in [("crypto up/down", "crypto-updown"), ("crypto price levels", "crypto"), ("weather", "weather")] {
            let v: Vec<&Trade> = all.iter().filter(|t| (t.end >= cut) == exam && t.cell.0 == f && t.edge.is_some()).collect();
            let (yes, no): (Vec<&Trade>, Vec<&Trade>) = v.iter().copied().partition(|t| t.edge.is_some_and(|e| e >= crate::check::MARGIN));
            o += &row(&format!("{part} {name}: all checkable"), &stat(&v));
            o += &row(&format!("{part} {name}: check says YES"), &stat(&yes));
            o += &row(&format!("{part} {name}: check says NO"), &stat(&no));
        }
    }
    let yes: Vec<&Trade> = all.iter().filter(|t| t.end >= cut && t.edge.is_some_and(|e| e >= crate::check::MARGIN)).collect();
    o += &row("**EXAM, all three, check says YES**", &stat(&yes));
    o + &account_line(&yes)
}

pub fn account_line(v: &[&Trade]) -> String {
    let a = account(v, 500.0);
    let days = v.iter().map(|t| t.t).max().unwrap_or(0) - v.iter().map(|t| t.t).min().unwrap_or(0);
    format!("\n$500 account on the exam part, $25 a buy: end ${:.2}, {} buys, {} losses, {} skipped for lack of cash, worst drop ${:.2}, {:.1} days.\n", a.end_cash, a.trades, a.losses, a.skipped, a.worst_drop, days as f64 / 86400.0)
}

pub fn row(name: &str, s: &Stat) -> String {
    format!("| {name} | {} | {} | {} | {:.2}c | {:.2}% | {:+.2}% | {:+.2}% to {:+.2}% |\n", s.n, s.clusters, s.losses, s.cost * 100.0, s.win * 100.0, s.roi * 100.0, s.lo * 100.0, s.hi * 100.0)
}
pub const HEAD: &str = "| Group | Buys | Separate events | Losses | Avg cost | Won | Return per buy | 95% range |\n|---|---|---|---|---|---|---|---|\n";

/// The same rows for past data and live paper, so the two can be compared line by line.
pub fn table(all: &[Trade]) -> String {
    let pick = |name: &str, f: &dyn Fn(&Trade) -> bool| row(name, &stat(&all.iter().filter(|t| f(t)).collect::<Vec<_>>()));
    let mut o = pick("everything 90-99.5c", &|_| true);
    o += &pick("simple rule: 95-98.5c, last 24 h", &|t| (1..=3).contains(&t.cell.1) && (1..=2).contains(&t.cell.2));
    for (w, name) in WINDOWS.iter().enumerate() { o += &pick(name, &|t| t.cell.1 == w); }
    for (b, r) in BANDS.iter().enumerate() { o += &pick(&format!("price {:.1}-{:.1}c", r.0 * 100.0, r.1 * 100.0), &|t| t.cell.2 == b); }
    for c in all.iter().map(|t| &t.cell.0).collect::<std::collections::BTreeSet<_>>() { o += &pick(c, &|t| &t.cell.0 == c); }
    o
}

pub fn report(dir: &Path) -> Result<()> {
    let tapes: Vec<Tape> = read(&dir.join("trades.jsonl"));
    let mut ends: Vec<i64> = tapes.iter().map(|t| t.m.end).collect();
    ends.sort();
    anyhow::ensure!(!ends.is_empty(), "no trades downloaded");
    let cut = ends[ends.len() * 6 / 10];
    let nopay = tapes.iter().filter(|t| t.m.pay0.is_none()).count();
    let known: std::collections::HashMap<(String, i64), f64> = read::<Checked>(&dir.join("checks.jsonl")).into_iter().filter_map(|c| Some(((c.cond, c.seen), c.p0?))).collect();
    let mut o = format!("# Near-certain strategy, past-data test\n\n{} markets, {} trades. Unclear payout (left out): {nopay}. Learning part ends {}, exam part is everything after.\n", tapes.len(), tapes.iter().map(|t| t.prints.len()).sum::<usize>(), iso(cut));
    for (mode, f) in [("TAKER: buy at the ask, fee included", taker_entries as fn(&Market, &[Print], i64) -> Vec<Entry>), ("MAKER: post a bid 1c lower and wait", maker_entries)] {
        let all: Vec<Trade> = tapes.iter().flat_map(|t| f(&t.m, &t.prints, t.from).into_iter().filter_map(|e| {
            let mut r = to_trade(&t.m, &e)?;
            r.edge = known.get(&(t.m.cond.clone(), e.seen)).map(|p| if e.x == 0 { *p } else { 1.0 - *p } - e.cost);
            Some(r)
        }).collect::<Vec<_>>()).collect();
        o += &format!("\n## {mode}\n\n{HEAD}");
        o += &table(&all);
        let mut cells: BTreeMap<&(String, usize, usize), Vec<&Trade>> = BTreeMap::new();
        for t in &all { cells.entry(&t.cell).or_default().push(t); }
        // A group passes the learning part only if one extra surprise loss would still leave a profit.
        let picked: Vec<_> = cells.iter().filter(|(_, v)| {
            let s = stat(&v.iter().filter(|t| t.end < cut).copied().collect::<Vec<_>>());
            s.clusters >= 30 && s.roi_plus_loss > 0.0
        }).collect();
        o += &format!("\n### Groups that passed the learning part ({} of {}), and their exam\n\n{HEAD}", picked.len(), cells.len());
        let mut exam: Vec<&Trade> = vec![];
        for (c, v) in &picked {
            let (a, b): (Vec<&Trade>, Vec<&Trade>) = v.iter().copied().partition(|t| t.end < cut);
            let name = format!("{} / {} / {:.1}-{:.1}c", c.0, WINDOWS[c.1], BANDS[c.2].0 * 100.0, BANDS[c.2].1 * 100.0);
            o += &row(&format!("{name} LEARN"), &stat(&a)); o += &row(&format!("{name} EXAM"), &stat(&b));
            exam.extend(b);
        }
        let s = stat(&exam);
        o += &row("**ALL PICKED, EXAM ONLY**", &s);
        o += &account_line(&exam);
        // Stress tests: we are slower than the buyer whose price we copy, or we take only one buy per event.
        o += &format!("\n### Stress tests on the picked groups, exam only\n\n{HEAD}");
        for extra in [0.0, 0.005, 0.01, 0.02] {
            let v: Vec<Trade> = exam.iter().map(|t| Trade { cost: t.cost + extra, ..(*t).clone() }).collect();
            o += &row(&format!("every buy costs {:.1}c more", extra * 100.0), &stat(&v.iter().collect::<Vec<_>>()));
        }
        let mut first: Vec<&Trade> = exam.clone();
        first.sort_by_key(|t| t.t);
        let mut seen = HashSet::new();
        first.retain(|t| seen.insert(t.cluster.clone()));
        o += &row("first buy of each event only", &stat(&first));
        o += &row("full $25 was available", &stat(&exam.iter().filter(|t| t.usd >= ORDER_USD - 0.01).copied().collect::<Vec<_>>()));
        for c in exam.iter().map(|t| &t.cell.0).collect::<std::collections::BTreeSet<_>>() { o += &row(&format!("{c} only"), &stat(&exam.iter().filter(|t| &t.cell.0 == c).copied().collect::<Vec<_>>())); }
        o += &check_table(&all, cut);
    }
    fs::write(dir.join("REPORT.md"), &o)?;
    println!("{o}");
    Ok(())
}
