//! Strategy rules and statistics. Pure functions: no network, no clock.
use crate::api::{Market, Print};
use std::collections::BTreeMap;

pub const BANDS: [(f64, f64); 4] = [(0.90, 0.95), (0.95, 0.97), (0.97, 0.985), (0.985, 0.995)];
pub const WINDOWS: [&str; 5] = ["7d-24h before", "24h-6h before", "6h-1h before", "last hour", "after start/end"];
/// Seconds between seeing a price and our order reaching the book.
pub const DELAY: i64 = 5;
/// A signal is dropped when no later print confirms it within this time.
pub const PATIENCE: i64 = 600;
pub const ORDER_USD: f64 = 25.0;

pub fn window(end: i64, t: i64) -> Option<usize> {
    let left = end - t;
    match left {
        l if l <= 0 => Some(4),
        l if l <= 3600 => Some(3),
        l if l <= 6 * 3600 => Some(2),
        l if l <= 24 * 3600 => Some(1),
        l if l <= 7 * 24 * 3600 => Some(0),
        _ => None,
    }
}

pub fn band(p: f64) -> Option<usize> {
    BANDS.iter().position(|b| p >= b.0 - 1e-9 && p < b.1 - 1e-9)
}

pub fn taker_fee(rate: f64, p: f64) -> f64 {
    rate * p * (1.0 - p)
}

#[derive(Clone, Debug)]
pub struct Entry {
    /// When the bot decided, before the fill at `t`.
    pub seen: i64,
    pub t: i64,
    pub x: u8,
    pub cost: f64,
    pub usd: f64,
    pub window: usize,
    pub band: usize,
}

pub fn payout(m: &Market, x: u8) -> Option<f64> {
    m.pay0.map(|p| if x == 0 { p } else { 1.0 - p })
}

/// Take the ask. A print shows the price; we pay the NEXT print's price at least DELAY later, never the one we saw.
/// `prints` must be in time order. At most one entry per market, window and band.
pub fn taker_entries(m: &Market, prints: &[Print], covered_from: i64) -> Vec<Entry> {
    let mut out: Vec<Entry> = Vec::new();
    for x in 0..2u8 {
        let mut seen = [[false; 4]; 5];
        let side: Vec<&Print> = prints.iter().filter(|p| p.x == x).collect();
        for (j, sig) in side.iter().enumerate() {
            let (Some(w), Some(b)) = (window(m.end, sig.t), band(sig.p)) else { continue };
            if seen[w][b] || sig.t < covered_from { continue; }
            let Some(f) = side[j + 1..].iter().find(|f| f.t >= sig.t + DELAY) else { continue };
            if f.t > sig.t + PATIENCE || band(f.p) != Some(b) || window(m.end, f.t) != Some(w) { continue; }
            let usd = ORDER_USD.min(f.sz * f.p);
            if usd < 5.0 * f.p { continue; }
            seen[w][b] = true;
            out.push(Entry { seen: sig.t, t: f.t, x, cost: f.p + taker_fee(m.fee, f.p), usd, window: w, band: b });
        }
    }
    // Both sides of a market can reach the band when the price turns. A live bot has bought the first one in time.
    out.sort_by_key(|e| e.t);
    let mut taken = [[false; 4]; 5];
    out.retain(|e| !std::mem::replace(&mut taken[e.window][e.band], true));
    out
}

/// Post a bid one cent below the seen ask and wait an hour. Filled only when a trade goes THROUGH the bid.
pub fn maker_entries(m: &Market, prints: &[Print], covered_from: i64) -> Vec<Entry> {
    let mut out: Vec<Entry> = Vec::new();
    let mut seen = [[false; 4]; 5];
    for (j, sig) in prints.iter().enumerate() {
        let bid = ((sig.p - 0.01) * 1000.0).round() / 1000.0;
        let (Some(w), Some(b)) = (window(m.end, sig.t), band(bid)) else { continue };
        if seen[w][b] || sig.t < covered_from { continue; }
        seen[w][b] = true; // one order per cell, filled or not
        let hit = prints[j + 1..].iter().take_while(|f| f.t <= sig.t + 3600)
            .find(|f| f.t >= sig.t + DELAY && f.x != sig.x && 1.0 - f.p < bid - 1e-9);
        if let Some(f) = hit {
            out.push(Entry { seen: sig.t, t: f.t, x: sig.x, cost: bid, usd: ORDER_USD, window: w, band: b });
        }
    }
    out
}

#[derive(Clone, Debug)]
pub struct Trade {
    pub cell: (String, usize, usize),
    pub cluster: String,
    pub t: i64,
    pub end: i64,
    pub close: i64,
    pub cost: f64,
    pub usd: f64,
    pub pay: f64,
    pub q: String,
    /// Our own estimate minus the full cost. None when the outcome could not be checked.
    pub edge: Option<f64>,
}
impl Trade {
    pub fn roi(&self) -> f64 { self.pay / self.cost - 1.0 }
}

pub fn to_trade(m: &Market, e: &Entry) -> Option<Trade> {
    // Coins move together, so all crypto markets ending at the same time count as one bet.
    let cluster = if m.cat.starts_with("crypto") { format!("c{}", m.end) } else { m.event.clone() };
    Some(Trade { cell: (m.cat.clone(), e.window, e.band), cluster, t: e.t, end: m.end, close: m.close.max(e.t), cost: e.cost, usd: e.usd, pay: payout(m, e.x)?, q: m.q.clone(), edge: None })
}

#[derive(Clone, Debug, Default)]
pub struct Stat { pub n: usize, pub clusters: usize, pub losses: usize, pub cost: f64, pub win: f64, pub roi: f64, pub lo: f64, pub hi: f64, pub roi_plus_loss: f64 }

/// Equal-money mean return with a 95% interval from resampling whole clusters.
pub fn stat(ts: &[&Trade]) -> Stat {
    let n = ts.len();
    if n == 0 { return Stat::default(); }
    let f = n as f64;
    let mut g: BTreeMap<&str, (f64, f64)> = BTreeMap::new();
    for t in ts { let e = g.entry(&t.cluster).or_default(); e.0 += t.roi(); e.1 += 1.0; }
    let v: Vec<(f64, f64)> = g.into_values().collect();
    let sum: f64 = ts.iter().map(|t| t.roi()).sum();
    let mut rng = 0x9E3779B97F4A7C15u64;
    let mut boots: Vec<f64> = (0..1000).map(|_| {
        let (mut a, mut b) = (0.0, 0.0);
        for _ in 0..v.len() {
            rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17;
            let k = v[(rng % v.len() as u64) as usize];
            a += k.0; b += k.1;
        }
        a / b
    }).collect();
    boots.sort_by(f64::total_cmp);
    Stat {
        n, clusters: v.len(), losses: ts.iter().filter(|t| t.pay < 0.99).count(),
        cost: ts.iter().map(|t| t.cost).sum::<f64>() / f, win: ts.iter().map(|t| t.pay).sum::<f64>() / f,
        roi: sum / f, lo: boots[25], hi: boots[974], roi_plus_loss: (sum - 1.0) / (f + 1.0),
    }
}

#[derive(Debug, Default)]
pub struct Account { pub end_cash: f64, pub trades: usize, pub losses: usize, pub skipped: usize, pub worst_drop: f64 }

/// One account in time order: money stays locked until the market closes. One order per cluster.
pub fn account(ts: &[&Trade], start: f64) -> Account {
    let mut ts: Vec<&Trade> = ts.to_vec();
    ts.sort_by_key(|t| t.t);
    let mut a = Account { end_cash: start, ..Default::default() };
    let (mut open, mut used): (Vec<(i64, f64, f64)>, std::collections::HashSet<&str>) = (vec![], Default::default());
    let (mut equity, mut peak) = (start, start);
    let settle = |open: &mut Vec<(i64, f64, f64)>, a: &mut Account, equity: &mut f64, peak: &mut f64, now: i64| {
        open.sort_by_key(|o| o.0);
        while open.first().is_some_and(|o| o.0 <= now) {
            let (_, usd, back) = open.remove(0);
            a.end_cash += back; *equity += back - usd; *peak = peak.max(*equity);
            a.worst_drop = a.worst_drop.max(*peak - *equity);
        }
    };
    for t in ts {
        settle(&mut open, &mut a, &mut equity, &mut peak, t.t);
        if !used.insert(&t.cluster) { continue; }
        if t.usd > a.end_cash { a.skipped += 1; continue; }
        a.end_cash -= t.usd; a.trades += 1; a.losses += usize::from(t.pay < 0.99);
        open.push((t.close, t.usd, t.usd * t.pay / t.cost));
    }
    settle(&mut open, &mut a, &mut equity, &mut peak, i64::MAX);
    a
}

#[cfg(test)]
mod tests {
    use super::*;
    fn mkt(pay0: f64) -> Market {
        Market { cond: "c".into(), q: "q".into(), cat: "weather".into(), event: "e".into(), end: 100_000, close: 100_500, pay0: Some(pay0), fee: 0.0, toks: ["a".into(), "b".into()] }
    }
    fn pr(t: i64, x: u8, p: f64) -> Print { Print { t, x, p, sz: 100.0 } }

    #[test]
    fn pays_the_next_price_not_the_seen_one() {
        let e = taker_entries(&mkt(1.0), &[pr(99_000, 0, 0.95), pr(99_002, 0, 0.955), pr(99_010, 0, 0.96)], 0);
        assert_eq!(e.len(), 1);
        assert_eq!((e[0].cost, e[0].window, e[0].band), (0.96, 3, 1));
    }

    #[test]
    fn when_the_price_turns_the_first_side_in_time_is_the_buy() {
        let turn = [pr(98_000, 1, 0.95), pr(98_010, 1, 0.95), pr(99_000, 0, 0.95), pr(99_010, 0, 0.95)];
        let e = taker_entries(&mkt(1.0), &turn, 0);
        assert_eq!((e.len(), e[0].x, e[0].t), (1, 1, 98_010));
    }

    #[test]
    fn no_fill_when_price_left_or_nobody_traded_again() {
        assert!(taker_entries(&mkt(1.0), &[pr(99_000, 0, 0.95), pr(99_010, 0, 0.60)], 0).is_empty());
        assert!(taker_entries(&mkt(1.0), &[pr(99_000, 0, 0.95), pr(99_000 + PATIENCE + 1, 0, 0.95)], 0).is_empty());
        assert!(taker_entries(&mkt(1.0), &[pr(99_000, 0, 0.95), pr(99_010, 0, 0.95)], 99_001).is_empty(), "not covered");
    }

    #[test]
    fn maker_needs_a_trade_through_the_bid() {
        let at = [pr(99_000, 0, 0.97), pr(99_010, 1, 0.04)]; // bid side print at 0.96 = our bid: still queued
        assert!(maker_entries(&mkt(1.0), &at, 0).is_empty());
        let through = [pr(99_000, 0, 0.97), pr(99_010, 1, 0.05)];
        assert_eq!(maker_entries(&mkt(1.0), &through, 0)[0].cost, 0.96);
    }

    #[test]
    fn a_loss_costs_the_whole_stake_and_the_fee_counts() {
        let mut m = mkt(0.0); m.fee = 0.04;
        let e = taker_entries(&m, &[pr(99_000, 0, 0.95), pr(99_010, 0, 0.95)], 0);
        assert!((e[0].cost - (0.95 + 0.04 * 0.95 * 0.05)).abs() < 1e-12);
        assert_eq!(to_trade(&m, &e[0]).unwrap().roi(), -1.0);
    }

    #[test]
    fn account_locks_money_and_takes_one_bet_per_cluster() {
        let m = mkt(1.0);
        let mk = |t, cluster: &str, close| Trade { cell: ("w".into(), 0, 0), cluster: cluster.into(), t, end: 0, close, cost: 0.5, usd: 25.0, pay: 1.0, q: m.q.clone(), edge: None };
        let (a, b, c, d) = (mk(1, "a", 100), mk(2, "b", 100), mk(3, "a", 100), mk(200, "d", 300));
        let r = account(&[&a, &b, &c, &d], 25.0);
        assert_eq!((r.trades, r.skipped, r.end_cash), (2, 1, 75.0));
    }
}
