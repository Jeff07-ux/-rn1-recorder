//! Fast live paper test for crypto Up or Down markets. No real orders.
//!
//! Best asks are read twice per second. When an ask enters a band, the full book is read again after 0, 1, 2 and 5
//! seconds, and each speed gets its own paper buy at what that book really asks. One second is the main account:
//! rules fixed on 2026-12-23 before any result.
use crate::{api::*, backtest::*, check, core::*, live::{append, best_bid, post, settle, walk, Buy, Settled}};
use anyhow::Result;
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::{collections::{HashMap, HashSet}, fs, path::{Path, PathBuf}, sync::{atomic::{AtomicI64, Ordering}, Arc, Mutex}, time::{Duration, SystemTime, UNIX_EPOCH}};

pub const SPEEDS: [u64; 4] = [0, 1000, 2000, 5000];
pub const MAIN: u64 = 1000;
const TAG: &str = "102127";

#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct FastBuy { #[serde(flatten)] pub b: Buy, pub delay_ms: u64 }

type Key = (String, usize, u64);
struct Shared { http: reqwest::Client, slow: Limiter, wx: check::Weather, file: PathBuf, have: Mutex<HashSet<Key>>, open: Mutex<HashSet<(String, usize)>>, clock: AtomicI64 }

impl Shared {
    /// Exchange time in milliseconds. This PC's clock is off by about a second, which matters in the last minute.
    fn ms(&self) -> i64 { SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_millis() as i64).unwrap_or(0) + self.clock.load(Ordering::Relaxed) }
    fn now(&self) -> i64 { self.ms() / 1000 }
    async fn sync(&self) -> Result<()> {
        let a = SystemTime::now().duration_since(UNIX_EPOCH)?.as_millis() as i64;
        let v: Value = self.http.get("https://data-api.binance.vision/api/v3/time").send().await?.json().await?;
        let b = SystemTime::now().duration_since(UNIX_EPOCH)?.as_millis() as i64;
        if let Some(t) = v["serverTime"].as_i64() { if b - a < 2000 { self.clock.store(t - (a + b) / 2, Ordering::Relaxed); } }
        Ok(())
    }
}

/// What a buyer would get from this book: average price and dollars, if it is still the same near-certain price.
pub fn fill(book: &Value, seen: f64, b: usize) -> Option<(f64, f64)> {
    if best_bid(book) < seen - crate::live::MAX_SPREAD - 1e-9 { return None; }
    walk(book, ORDER_USD, seen + 0.01).filter(|(p, _)| band(*p) == Some(b))
}

async fn universe(s: &Shared) -> Result<Vec<Market>> {
    let (mut out, mut cur, t) = (vec![], None::<String>, s.now());
    loop {
        let mut q = vec![("closed", "false".into()), ("limit", "100".into()), ("tag_id", TAG.into()), ("end_date_min", iso(t)), ("end_date_max", iso(t + 3700))];
        if let Some(c) = &cur { q.push(("after_cursor", c.clone())); }
        let v = get(&s.http, &s.slow, &format!("{GAMMA}/markets/keyset"), &q).await?;
        let ms = v["markets"].as_array().cloned().unwrap_or_default();
        out.extend(ms.iter().filter_map(parse_market).filter(|m| m.cat == "crypto-updown" && check::parse_claim(&m.q).is_some()));
        let next = v["next_cursor"].as_str().map(String::from);
        if ms.is_empty() || next.is_none() || next == cur { return Ok(out); }
        cur = next;
    }
}

async fn signal(s: Arc<Shared>, m: Market, x: u8, seen: f64, b: usize) {
    let t0 = s.ms();
    let est = async { check::estimate(&s.http, &s.slow, &s.wx, &m, t0 / 1000).await.ok().flatten() };
    let books = async {
        let mut got = vec![];
        for d in SPEEDS {
            if s.have.lock().is_ok_and(|h| h.contains(&(m.cond.clone(), b, d))) { continue; }
            tokio::time::sleep(Duration::from_millis((t0 + d as i64 - s.ms()).max(0) as u64)).await;
            if s.now() >= m.end { break; }
            let Ok(v) = post(&s.http, "books", &json!([{"token_id": m.toks[x as usize]}])).await else { continue };
            if let Some((p, usd)) = fill(&v[0], seen, b) { got.push((d, s.now(), best_bid(&v[0]), p, usd)); }
        }
        got
    };
    let (p0, got) = tokio::join!(est, books);
    for (d, t, bid, p, usd) in got {
        if !s.have.lock().is_ok_and(|mut h| h.insert((m.cond.clone(), b, d))) { continue; }
        let buy = FastBuy { b: Buy { m: m.clone(), t, x, window: 3, band: b, seen, bid, cost: p + taker_fee(m.fee, p), usd, p0 }, delay_ms: d };
        if let Err(e) = append(&s.file, &buy) { eprintln!("save: {e}"); }
    }
    if let Ok(mut o) = s.open.lock() { o.remove(&(m.cond, b)); }
}

pub async fn run(dir: &Path, hours: f64) -> Result<()> {
    let file = dir.join("fast_buys.jsonl");
    let have = read::<FastBuy>(&file).into_iter().map(|f| (f.b.m.cond, f.b.band, f.delay_ms)).collect();
    let s = Arc::new(Shared { http: client()?, slow: Limiter::per_sec(20.0), wx: Default::default(), file, have: Mutex::new(have), open: Default::default(), clock: AtomicI64::new(0) });
    s.sync().await?;
    println!("{} fast test started, PC clock off by {} ms", iso(s.now()), s.clock.load(Ordering::Relaxed));
    // Slow jobs run beside the price loop so they never delay it.
    let list: Arc<Mutex<Vec<Market>>> = Default::default();
    let (s2, l2, d2) = (s.clone(), list.clone(), dir.to_path_buf());
    let side = tokio::spawn(async move {
        for n in 0u64.. {
            match universe(&s2).await { Ok(v) => if let Ok(mut l) = l2.lock() { *l = v }, Err(e) => eprintln!("{} market list: {e}", iso(s2.now())) }
            if n % 3 == 0 { if let Err(e) = settle(&s2.http, &s2.slow, &s2.file, &d2.join("fast_settled.jsonl")).await { eprintln!("{} results: {e}", iso(s2.now())); } }
            if n % 10 == 0 { let _ = s2.sync().await; }
            if n % 60 == 0 { println!("{} markets {}, paper buys {}", iso(s2.now()), l2.lock().map(|l| l.len()).unwrap_or(0), s2.have.lock().map(|h| h.len()).unwrap_or(0)); }
            tokio::time::sleep(Duration::from_secs(60)).await;
        }
    });
    let (stop, mut asks, mut tick, mut bad) = (s.now() + (hours * 3600.0) as i64, HashMap::<String, f64>::new(), 0u64, 0u64);
    while s.now() < stop {
        let (t0, now) = (s.ms(), s.now());
        let ms: Vec<Market> = list.lock().map(|l| l.clone()).unwrap_or_default();
        // Every round: markets that are leaning or about to end. Every tenth round: all others.
        let hot: Vec<&Market> = ms.iter().filter(|m| window(m.end, now) == Some(3) && (tick % 10 == 0 || m.end - now < 300 || m.toks.iter().any(|k| asks.get(k).is_some_and(|a| (0.75..=1.0).contains(a))))).collect();
        let toks: Vec<&String> = hot.iter().flat_map(|m| m.toks.iter()).collect();
        if !toks.is_empty() {
            let body = json!(toks.iter().take(500).map(|k| json!({"token_id": k, "side": "SELL"})).collect::<Vec<_>>());
            match post(&s.http, "prices", &body).await {
                Ok(v) => for k in toks { asks.insert(k.clone(), v[k.as_str()]["SELL"].as_str().and_then(|a| a.parse().ok()).unwrap_or(9.0)); },
                Err(e) => { bad += 1; asks.clear(); if bad % 100 == 1 { eprintln!("{} prices: {e} ({bad} so far)", iso(now)); } }
            }
            for m in hot { for x in 0..2u8 {
                let Some((a, b)) = asks.get(&m.toks[x as usize]).and_then(|a| Some((*a, band(*a)?))) else { continue };
                let done = s.have.lock().is_ok_and(|h| SPEEDS.iter().all(|d| h.contains(&(m.cond.clone(), b, *d))));
                if done || !s.open.lock().is_ok_and(|mut o| o.insert((m.cond.clone(), b))) { continue; }
                tokio::spawn(signal(s.clone(), m.clone(), x, a, b));
            } }
        }
        tick += 1;
        if tick % 7200 == 0 { asks.clear(); }
        tokio::select! {
            _ = tokio::time::sleep(Duration::from_millis((500 - (s.ms() - t0)).clamp(20, 500) as u64)) => {}
            _ = tokio::signal::ctrl_c() => break,
        }
    }
    side.abort();
    settle(&s.http, &s.slow, &s.file, &dir.join("fast_settled.jsonl")).await
}

pub fn report(dir: &Path) -> Result<()> {
    let buys: Vec<FastBuy> = read(&dir.join("fast_buys.jsonl"));
    let pay: HashMap<String, Settled> = read::<Settled>(&dir.join("fast_settled.jsonl")).into_iter().map(|s| (s.cond.clone(), s)).collect();
    let ts: Vec<(u64, i64, Trade)> = buys.iter().filter_map(|f| {
        let (b, s) = (&f.b, pay.get(&f.b.m.cond)?);
        let m = Market { pay0: Some(s.pay0), close: s.close, ..b.m.clone() };
        let mut t = to_trade(&m, &Entry { seen: b.t, t: b.t, x: b.x, cost: b.cost, usd: b.usd, window: b.window, band: b.band })?;
        t.edge = b.p0.map(|p| if b.x == 0 { p } else { 1.0 - p } - b.cost);
        let secs = match check::parse_claim(&b.m.q) { Some(check::Claim::UpDown { secs, .. }) => secs, _ => 0 };
        Some((f.delay_ms, secs, t))
    }).collect();
    let row = |name: String, f: &dyn Fn(&(u64, i64, Trade)) -> bool| row(&name, &stat(&ts.iter().filter(|t| f(t)).map(|t| &t.2).collect::<Vec<_>>()));
    let target = |t: &Trade| t.cell.2 <= 1; // 90c to 97c, the group that passed the past-data exam
    let mut o = format!("# Crypto Up or Down, fast live paper test\n\nPaper buys {} over four speeds, finished {}. Judged group: 90-97c, last hour, 1 second.\n\n{HEAD}", buys.len(), ts.len());
    for d in SPEEDS { o += &row(format!("90-97c, {} s after the signal{}", d / 1000, if d == MAIN { " (MAIN)" } else { "" }), &|t| t.0 == d && target(&t.2)); }
    for (b, r) in BANDS.iter().enumerate() { o += &row(format!("1 s, price {:.1}-{:.1}c", r.0 * 100.0, r.1 * 100.0), &|t| t.0 == MAIN && t.2.cell.2 == b); }
    for (n, s) in [("5 minutes", 300), ("15 minutes", 900), ("1 hour", 3600), ("4 hours", 14400)] { o += &row(format!("1 s, 90-97c, {n} markets"), &|t| t.0 == MAIN && target(&t.2) && t.1 == s); }
    o += &row("1 s, 90-97c, Binance check YES".into(), &|t| t.0 == MAIN && target(&t.2) && t.2.edge.is_some_and(|e| e >= check::MARGIN));
    o += &row("1 s, 90-97c, Binance check NO".into(), &|t| t.0 == MAIN && target(&t.2) && t.2.edge.is_some_and(|e| e < check::MARGIN));
    o += &account_line(&ts.iter().filter(|t| t.0 == MAIN && target(&t.2)).map(|t| &t.2).collect::<Vec<_>>()).replace("on the exam part", "1 s, 90-97c");
    fs::write(dir.join("FAST_REPORT.md"), &o)?;
    println!("{o}");
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    fn book(bid: &str, ask: &str, size: &str) -> Value { json!({"bids":[{"price":bid,"size":"50"}],"asks":[{"price":ask,"size":size}]}) }

    #[test]
    fn fills_only_when_the_same_price_is_really_there() {
        assert_eq!(fill(&book("0.94", "0.95", "100"), 0.95, 1).map(|f| f.0), Some(0.95));
        assert!(fill(&book("0.94", "0.97", "100"), 0.95, 1).is_none(), "price ran away");
        assert!(fill(&book("0.60", "0.70", "100"), 0.95, 1).is_none(), "price crashed");
        assert!(fill(&book("0.80", "0.95", "100"), 0.95, 1).is_none(), "empty book");
        assert!(fill(&book("0.94", "0.95", "4"), 0.95, 1).is_none(), "under 5 shares");
        assert!(fill(&Value::Null, 0.95, 1).is_none());
    }

    #[test]
    fn saved_buys_can_be_read_back() {
        let m = Market { cond: "c".into(), q: "Bitcoin Up or Down - December 23, 7:00AM-7:05AM ET".into(), cat: "crypto-updown".into(), event: "e".into(), end: 10, close: 0, pay0: None, fee: 0.07, toks: ["a".into(), "b".into()] };
        let f = FastBuy { b: Buy { m, t: 5, x: 1, window: 3, band: 1, seen: 0.95, bid: 0.94, cost: 0.953, usd: 25.0, p0: Some(0.02) }, delay_ms: 1000 };
        let s = serde_json::to_string(&f).unwrap();
        assert_eq!(serde_json::from_str::<FastBuy>(&s).unwrap().delay_ms, 1000);
        assert_eq!(serde_json::from_str::<Buy>(&s).unwrap().m.cond, "c", "the result checker reads the same file");
    }
}
