//! Paper only: this program has no wallet, no key and no code that can send an order.
mod api;
mod backtest;
mod check;
mod core;
mod fast;
mod live;
mod record;
use std::{path::PathBuf, time::{SystemTime, UNIX_EPOCH}};

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    let a: Vec<String> = std::env::args().collect();
    let dir = PathBuf::from(std::env::var("RUSTBOT_DATA").unwrap_or_else(|_| "data".into()));
    std::fs::create_dir_all(&dir)?;
    let now = SystemTime::now().duration_since(UNIX_EPOCH)?.as_secs() as i64;
    let n = |d: i64| a.get(2).and_then(|s| s.parse().ok()).unwrap_or(d);
    let hours = |d: f64| a.get(2).and_then(|s| s.parse().ok()).unwrap_or(d); // part hours allowed, 0 = only fetch results
    match a.get(1).map(String::as_str) {
        Some("markets") => backtest::markets(&dir, n(40), now).await,
        Some("trades") => backtest::trades(&dir, n(3000) as usize).await,
        Some("checks") => backtest::checks(std::path::Path::new("."), &dir).await,
        Some("report") => backtest::report(&dir),
        Some("live") => live::run(&dir, hours(24.0)).await,
        Some("record") => record::run(&dir, n(30) as f64, 600.0).await,
        Some("fast") => fast::run(&dir, hours(168.0)).await,
        Some("fast-report") => fast::report(&dir),
        Some("live-report") => live::report(&dir),
        _ => { println!("rustbot markets [days] | trades [per category] | checks | report | live [hours] | live-report | fast [hours] | fast-report"); Ok(()) }
    }
}
