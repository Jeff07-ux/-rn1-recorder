//! Light exact-time recorder for 5-minute Up or Down markets. Reads the real order book of the Up side several times a
//! second and saves the best five levels with send and receive times on the exchange clock. No orders, no websocket.
use crate::api::*;
use anyhow::{Context, Result};
use serde_json::{json, Value};
use std::{fs, io::Write, path::Path, sync::{atomic::{AtomicBool, AtomicI64, AtomicU64, Ordering::Relaxed}, Arc, Mutex}, time::{Duration, Instant, SystemTime, UNIX_EPOCH}};

const COINS: [&str; 4] = ["btc", "eth", "sol", "xrp"];
const EVERY: Duration = Duration::from_millis(200);
const CLOB: &str = "https://clob.polymarket.com";

fn pc_ms() -> i64 { SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_millis() as i64).unwrap_or(0) }

/// Best `n` levels, best price first. The API lists the best price last, so sort instead of trusting the order.
pub fn top(book: &Value, side: &str, n: usize) -> Vec<(f64, f64)> {
    let num = |v: &Value| v.as_str().and_then(|s| s.parse::<f64>().ok());
    let mut l: Vec<(f64, f64)> = book[side].as_array().into_iter().flatten().filter_map(|e| Some((num(&e["price"])?, num(&e["size"])?))).collect();
    l.sort_by(|a, b| if side == "bids" { b.0.total_cmp(&a.0) } else { a.0.total_cmp(&b.0) });
    l.truncate(n);
    l
}

/// Clock difference to the exchange, from the fastest of five tries.
async fn offset(http: &reqwest::Client) -> Result<i64> {
    let mut best = (i64::MAX, 0);
    for _ in 0..5 {
        let a = pc_ms();
        let v: Value = http.get("https://data-api.binance.vision/api/v3/time").send().await?.json().await?;
        let b = pc_ms();
        if let Some(t) = v["serverTime"].as_i64() { if b - a < best.0 { best = (b - a, t - (a + b) / 2); } }
    }
    Ok(best.1)
}

async fn market(http: &reqwest::Client, lim: &Limiter, coin: &str, start: i64) -> Result<(String, String)> {
    let v = get(http, lim, &format!("{GAMMA}/markets"), &[("slug", format!("{coin}-updown-5m-{start}"))]).await?;
    let m = v.get(0).context("market not listed yet")?;
    let toks: Vec<String> = serde_json::from_str(m["clobTokenIds"].as_str().context("no tokens")?)?;
    Ok((m["conditionId"].as_str().context("no id")?.into(), toks.first().context("no token")?.clone()))
}

pub async fn run(dir: &Path, minutes: f64, max_mb: f64) -> Result<()> {
    let http = client()?;
    let lim = Arc::new(Limiter::per_sec(5.0));
    let clock = Arc::new(AtomicI64::new(offset(&http).await?));
    let (bytes, fails, stop) = (Arc::new(AtomicU64::new(0)), Arc::new(AtomicU64::new(0)), Arc::new(AtomicBool::new(false)));
    let path = dir.join(format!("record_{}.jsonl", (pc_ms() + clock.load(Relaxed)) / 1000));
    let out = Arc::new(Mutex::new(std::io::BufWriter::new(fs::File::create(&path)?)));
    println!("saving to {}, clock off by {} ms", path.display(), clock.load(Relaxed));
    let mut jobs = vec![];
    for coin in COINS {
        let (http, lim, clock, bytes, fails, stop, out) = (http.clone(), lim.clone(), clock.clone(), bytes.clone(), fails.clone(), stop.clone(), out.clone());
        jobs.push(tokio::spawn(async move {
            let mut cur = (0i64, String::new());
            let mut tick = tokio::time::interval(EVERY);
            tick.set_missed_tick_behavior(tokio::time::MissedTickBehavior::Skip);
            while !stop.load(Relaxed) {
                tick.tick().await;
                let now = pc_ms() + clock.load(Relaxed);
                let start = now / 300_000 * 300;
                if cur.0 != start {
                    match market(&http, &lim, coin, start).await {
                        Ok((cond, tok)) => { if let Ok(mut o) = out.lock() { let _ = writeln!(o, "{}", json!({"coin": coin, "start": start, "cond": cond})); } cur = (start, tok); }
                        Err(_) => { fails.fetch_add(1, Relaxed); tokio::time::sleep(Duration::from_secs(1)).await; continue; }
                    }
                }
                let a = pc_ms();
                let text = async { http.get(format!("{CLOB}/book")).query(&[("token_id", &cur.1)]).send().await?.error_for_status()?.text().await }.await;
                let (b, o) = (pc_ms(), clock.load(Relaxed));
                let Ok(text) = text else { fails.fetch_add(1, Relaxed); continue };
                bytes.fetch_add(text.len() as u64, Relaxed);
                let Ok(v) = serde_json::from_str::<Value>(&text) else { fails.fetch_add(1, Relaxed); continue };
                let ts = v["timestamp"].as_str().and_then(|s| s.parse::<i64>().ok());
                if let Ok(mut w) = out.lock() { let _ = writeln!(w, "{}", json!([coin, start, a + o, b + o, ts, top(&v, "bids", 5), top(&v, "asks", 5)])); }
            }
        }));
    }
    let (t0, mut last) = (Instant::now(), 0);
    while t0.elapsed().as_secs_f64() < minutes * 60.0 && !stop.load(Relaxed) {
        tokio::time::sleep(Duration::from_secs(1)).await;
        let mb = bytes.load(Relaxed) as f64 / 1e6;
        if mb > max_mb { println!("data limit reached"); break; }
        let min = t0.elapsed().as_secs() / 60;
        if min > last {
            last = min;
            if let Ok(mut o) = out.lock() { let _ = o.flush(); }
            if let Ok(x) = offset(&http).await { clock.store(x, Relaxed); }
            println!("minute {min}: {mb:.1} MB unpacked, {} failed reads, clock {} ms", fails.load(Relaxed), clock.load(Relaxed));
        }
    }
    stop.store(true, Relaxed);
    for j in jobs { let _ = j.await; }
    if let Ok(mut o) = out.lock() { o.flush()?; }
    println!("done");
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn best_levels_come_first() {
        let b = json!({"bids":[{"price":"0.01","size":"9"},{"price":"0.52","size":"3"},{"price":"0.40","size":"1"}],"asks":[{"price":"0.99","size":"5"},{"price":"0.54","size":"7"}]});
        assert_eq!(top(&b, "bids", 2), vec![(0.52, 3.0), (0.40, 1.0)]);
        assert_eq!(top(&b, "asks", 5)[0], (0.54, 7.0));
        assert!(top(&Value::Null, "asks", 5).is_empty());
    }
}
