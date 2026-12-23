//! Live paper test on today's real order books. Buys are only written to a file.
//!
//! Every 10 minutes: list open markets ending within 24 h (or already started). Every 30 seconds: read best asks.
//! When an ask enters a price band: wait DELAY seconds, read the full book again, and pay what that book really asks.
//! At most one paper buy per market, window and band, so every group is measured, good or bad.
use crate::{api::*, backtest::read, core::*};
use anyhow::Result;
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::{collections::{HashMap, HashSet}, fs, io::Write, path::Path, time::{Duration, SystemTime, UNIX_EPOCH}};

/// Largest gap between best bid and the ask we pay.
pub const MAX_SPREAD: f64 = 0.04;
const CLOB: &str = "https://clob.polymarket.com";

#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct Buy { pub m: Market, pub t: i64, pub x: u8, pub window: usize, pub band: usize, pub seen: f64, pub bid: f64, pub cost: f64, pub usd: f64,
    /// Real-world check: our own chance that outcome 0 wins.
    #[serde(default)] pub p0: Option<f64> }
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct Settled { pub cond: String, pub pay0: f64, pub close: i64 }

fn now() -> i64 { SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_secs() as i64).unwrap_or(0) }
pub fn append<T: Serialize>(p: &Path, v: &T) -> Result<()> {
    // One lock and one write per line: several tasks save at the same moment.
    static LOCK: std::sync::Mutex<()> = std::sync::Mutex::new(());
    let line = serde_json::to_string(v)? + "\n";
    let _one = LOCK.lock();
    fs::OpenOptions::new().create(true).append(true).open(p)?.write_all(line.as_bytes())?;
    Ok(())
}

/// Spend up to `usd` on asks no higher than `cap`. Returns (average price, dollars), or None under 5 shares.
pub fn walk(book: &Value, usd: f64, cap: f64) -> Option<(f64, f64)> {
    let f = |v: &Value, k: &str| v[k].as_str().and_then(|s| s.parse::<f64>().ok());
    let mut asks: Vec<(f64, f64)> = book["asks"].as_array()?.iter().filter_map(|a| Some((f(a, "price")?, f(a, "size")?))).filter(|a| a.0 <= cap + 1e-9).collect();
    asks.sort_by(|a, b| a.0.total_cmp(&b.0));
    let (mut paid, mut got) = (0.0, 0.0);
    for (p, z) in asks {
        let q = z.min((usd - paid) / p);
        paid += q * p; got += q;
        if usd - paid < 0.01 { break; }
    }
    (got >= 5.0).then(|| (paid / got, paid))
}

pub fn best_bid(book: &Value) -> f64 {
    book["bids"].as_array().map(|a| a.iter().filter_map(|b| b["price"].as_str()?.parse::<f64>().ok()).fold(0.0, f64::max)).unwrap_or(0.0)
}

pub async fn post(http: &reqwest::Client, path: &str, body: &Value) -> Result<Value> {
    Ok(http.post(format!("{CLOB}/{path}")).json(body).send().await?.error_for_status()?.json().await?)
}

async fn universe(http: &reqwest::Client, lim: &Limiter) -> Result<Vec<Market>> {
    let (mut out, mut cur, t) = (vec![], None::<String>, now());
    loop {
        let mut q = vec![("closed", "false".into()), ("limit", "100".into()), ("volume_num_min", "1".into()), ("end_date_min", iso(t - 6 * 3600)), ("end_date_max", iso(t + 86400))];
        if let Some(c) = &cur { q.push(("after_cursor", c.clone())); }
        let v = get(http, lim, &format!("{GAMMA}/markets/keyset"), &q).await?;
        let ms = v["markets"].as_array().cloned().unwrap_or_default();
        out.extend(ms.iter().filter(|m| m["acceptingOrders"].as_bool() != Some(false)).filter_map(parse_market));
        let next = v["next_cursor"].as_str().map(String::from);
        if ms.is_empty() || next.is_none() || next == cur { return Ok(out); }
        cur = next;
    }
}

pub async fn run(dir: &Path, hours: f64) -> Result<()> {
    let (http, lim) = (client()?, Limiter::per_sec(5.0));
    let (buys, settled) = (dir.join("live_buys.jsonl"), dir.join("live_settled.jsonl"));
    let mut have: HashSet<(String, usize, usize)> = read::<Buy>(&buys).into_iter().map(|b| (b.m.cond, b.window, b.band)).collect();
    let (stop, mut ms, mut refreshed, mut asks) = (now() + (hours * 3600.0) as i64, vec![], 0, HashMap::<String, f64>::new());
    let fast = Limiter::per_sec(20.0);
    let mut wx = crate::check::Weather::load(Path::new("."), dir);
    wx.delay = 0;
    let mut wx_at = 0;
    while now() < stop {
        let t0 = now();
        if t0 - refreshed >= 600 {
            match universe(&http, &lim).await { Ok(v) => { ms = v; refreshed = t0; } Err(e) => eprintln!("{} market list: {e}", iso(t0)) }
            if let Err(e) = settle(&http, &lim, &buys, &settled).await { eprintln!("{} results: {e}", iso(t0)); }
            println!("{} open markets {}, paper buys {}", iso(t0), ms.len(), have.len());
            asks.clear();
        }
        if t0 - wx_at >= 300 {
            match wx.refresh(&http, &lim, if wx_at == 0 { 30 } else { 3 }).await { Ok(n) => { if wx_at == 0 { println!("weather reports loaded {n}"); } wx_at = t0; } Err(e) => eprintln!("{} weather: {e}", iso(t0)) }
        }
        // Quiet far-away markets are read only on the round after each refresh.
        let hot: Vec<&Market> = ms.iter().filter(|m| m.end - t0 < 3600 || m.toks.iter().any(|k| asks.get(k).is_none_or(|a| (0.85..1.0).contains(a)))).collect();
        let toks: Vec<&String> = hot.iter().flat_map(|m| m.toks.iter()).collect();
        for c in toks.chunks(500) {
            let body = json!(c.iter().map(|k| json!({"token_id": k, "side": "SELL"})).collect::<Vec<_>>());
            match post(&http, "prices", &body).await {
                Ok(v) => for k in c { asks.insert((*k).clone(), v[k.as_str()]["SELL"].as_str().and_then(|s| s.parse().ok()).unwrap_or(9.0)); },
                Err(e) => eprintln!("{} prices: {e}", iso(now())),
            }
        }
        let sig: Vec<(&Market, u8, f64, usize, usize)> = hot.iter().flat_map(|m| (0..2u8).map(move |x| (*m, x))).filter_map(|(m, x)| {
            let a = *asks.get(&m.toks[x as usize])?;
            let (w, b) = (window(m.end, t0)?, band(a)?);
            (!have.contains(&(m.cond.clone(), w, b))).then_some((m, x, a, w, b))
        }).collect();
        if !sig.is_empty() {
            tokio::time::sleep(Duration::from_secs(DELAY as u64)).await;
            for c in sig.chunks(100) {
                let body = json!(c.iter().map(|s| json!({"token_id": s.0.toks[s.1 as usize]})).collect::<Vec<_>>());
                let books = match post(&http, "books", &body).await { Ok(v) => v, Err(e) => { eprintln!("{} books: {e}", iso(now())); continue; } };
                let by: HashMap<&str, &Value> = books.as_array().map(|a| a.iter().filter_map(|b| Some((b["asset_id"].as_str()?, b))).collect()).unwrap_or_default();
                for (m, x, seen, w, b) in c {
                    let Some(book) = by.get(m.toks[*x as usize].as_str()) else { continue };
                    let Some((p, usd)) = walk(book, ORDER_USD, seen + 0.01) else { continue };
                    // A high ask over an empty book is not a near-certain outcome: buyers must agree with the price.
                    if best_bid(book) < seen - MAX_SPREAD - 1e-9 { continue; }
                    if band(p) != Some(*b) || !have.insert((m.cond.clone(), *w, *b)) { continue; }
                    let p0 = crate::check::estimate(&http, &fast, &wx, m, now()).await.unwrap_or_else(|e| { eprintln!("{} check: {e}", iso(now())); None });
                    append(&buys, &Buy { m: (*m).clone(), t: now(), x: *x, window: *w, band: *b, seen: *seen, bid: best_bid(book), cost: p + taker_fee(m.fee, p), usd, p0 })?;
                }
            }
        }
        tokio::select! {
            _ = tokio::time::sleep(Duration::from_secs((30 - (now() - t0)).max(1) as u64)) => {}
            _ = tokio::signal::ctrl_c() => break,
        }
    }
    settle(&http, &lim, &buys, &settled).await
}

pub async fn settle(http: &reqwest::Client, lim: &Limiter, buys: &Path, settled: &Path) -> Result<()> {
    let done: HashSet<String> = read::<Settled>(settled).into_iter().map(|s| s.cond).collect();
    let wait: Vec<String> = read::<Buy>(buys).into_iter().filter(|b| b.m.end < now() + 6 * 3600 && !done.contains(&b.m.cond)).map(|b| b.m.cond).collect::<HashSet<_>>().into_iter().collect();
    for c in wait.chunks(20) {
        let mut q: Vec<(&str, String)> = c.iter().map(|k| ("condition_ids", k.clone())).collect();
        q.push(("closed", "true".into())); q.push(("limit", "100".into()));
        let v = get(http, lim, &format!("{GAMMA}/markets"), &q).await?;
        for m in v.as_array().into_iter().flatten().filter_map(parse_market) {
            if let Some(p) = m.pay0 { append(settled, &Settled { cond: m.cond, pay0: p, close: m.close })?; }
        }
    }
    Ok(())
}

pub fn report(dir: &Path) -> Result<()> {
    let buys: Vec<Buy> = read(&dir.join("live_buys.jsonl"));
    let pay: HashMap<String, Settled> = read::<Settled>(&dir.join("live_settled.jsonl")).into_iter().map(|s| (s.cond.clone(), s)).collect();
    let ts: Vec<Trade> = buys.iter().filter_map(|b| {
        let s = pay.get(&b.m.cond)?;
        let m = Market { pay0: Some(s.pay0), close: s.close, ..b.m.clone() };
        let mut t = to_trade(&m, &Entry { seen: b.t, t: b.t, x: b.x, cost: b.cost, usd: b.usd, window: b.window, band: b.band })?;
        t.edge = b.p0.map(|p| if b.x == 0 { p } else { 1.0 - p } - b.cost);
        Some(t)
    }).collect();
    let mut o = format!("# Near-certain strategy, live paper test\n\nPaper buys {}, finished {}, waiting {}. Updated {}.\n\n{}", buys.len(), ts.len(), buys.len() - ts.len(), iso(now()), crate::backtest::HEAD);
    o += &crate::backtest::table(&ts);
    o += &crate::backtest::check_table(&ts, 0);
    fs::write(dir.join("LIVE_REPORT.md"), &o)?;
    println!("{o}");
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn lines_saved_at_the_same_moment_stay_whole() {
        let p = std::env::temp_dir().join(format!("rustbot-append-{}.jsonl", std::process::id()));
        let _ = fs::remove_file(&p);
        std::thread::scope(|s| for i in 0..8 { let p = &p; s.spawn(move || for j in 0..50 { append(p, &Settled { cond: format!("{i}-{j}"), pay0: 1.0, close: j }).unwrap(); }); });
        assert_eq!(read::<Settled>(&p).len(), 400);
        let _ = fs::remove_file(&p);
    }

    #[test]
    fn walks_the_real_book_and_respects_the_cap() {
        let b = json!({"asks":[{"price":"0.99","size":"500"},{"price":"0.96","size":"100"},{"price":"0.95","size":"10"}],"bids":[{"price":"0.90","size":"1"},{"price":"0.93","size":"1"}]});
        let (p, usd) = walk(&b, 25.0, 0.96).unwrap();
        assert!((usd - 25.0).abs() < 0.02 && p > 0.95 && p < 0.96);
        assert!((walk(&b, 25.0, 0.95).unwrap().1 - 9.5).abs() < 1e-9, "only 10 shares under the cap");
        assert!(walk(&b, 25.0, 0.94).is_none());
        assert_eq!(best_bid(&b), 0.93);
    }
}
