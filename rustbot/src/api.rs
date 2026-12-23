//! Read-only access to Polymarket's public data. No key, no wallet, no orders.
use anyhow::{anyhow, Result};
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::time::{Duration, Instant};
use tokio::sync::Mutex;

pub const GAMMA: &str = "https://gamma-api.polymarket.com";
pub const DATA: &str = "https://data-api.polymarket.com";
#[derive(Clone, Debug, Serialize, Deserialize, PartialEq)]
pub struct Market {
    pub cond: String,
    pub q: String,
    pub cat: String,
    pub event: String,
    /// Scheduled moment a live bot knows in advance: game start for sports, end date otherwise.
    pub end: i64,
    pub close: i64,
    /// Payout of outcome 0, known only after the market closed.
    pub pay0: Option<f64>,
    pub fee: f64,
    pub toks: [String; 2],
}

/// One trade, written as "somebody bought outcome `x` at ask `p`".
/// Selling outcome i at p is the same event as buying the other outcome at 1 - p.
#[derive(Clone, Copy, Debug, Serialize, Deserialize, PartialEq)]
pub struct Print {
    pub t: i64,
    pub x: u8,
    pub p: f64,
    pub sz: f64,
}

pub struct Limiter(Mutex<Instant>, Duration);
impl Limiter {
    pub fn per_sec(n: f64) -> Self {
        Self(Mutex::new(Instant::now()), Duration::from_secs_f64(1.0 / n))
    }
    pub async fn wait(&self) {
        let at = {
            let mut next = self.0.lock().await;
            let at = (*next).max(Instant::now());
            *next = at + self.1;
            at
        };
        tokio::time::sleep_until(at.into()).await;
    }
}

pub fn client() -> Result<reqwest::Client> {
    Ok(reqwest::Client::builder().timeout(Duration::from_secs(30)).gzip(true).user_agent("rustbot/0.1").build()?)
}

pub async fn get(http: &reqwest::Client, lim: &Limiter, url: &str, q: &[(&str, String)]) -> Result<Value> {
    let mut last = anyhow!("no attempt");
    for n in 0..6u32 {
        lim.wait().await;
        match http.get(url).query(q).send().await {
            Ok(r) if r.status().is_success() => match r.json().await {
                Ok(v) => return Ok(v),
                Err(e) => last = e.into(),
            },
            Ok(r) if r.status().is_client_error() && r.status().as_u16() != 429 => return Err(anyhow!("HTTP {} {url}", r.status())),
            Ok(r) => last = anyhow!("HTTP {} {url}", r.status()),
            Err(e) => last = e.into(),
        }
        tokio::time::sleep(Duration::from_millis(500 << n)).await;
    }
    Err(last)
}

/// "2026-12-15T01:00:00Z" or "2026-12-15 01:00:00.123+00" to epoch seconds. All feeds use UTC.
pub fn epoch(s: &str) -> Option<i64> {
    let n = |a: usize, b: usize| s.get(a..b)?.parse::<i64>().ok();
    let (y, m, d) = (n(0, 4)?, n(5, 7)?, n(8, 10)?);
    let secs = n(11, 13).unwrap_or(0) * 3600 + n(14, 16).unwrap_or(0) * 60 + n(17, 19).unwrap_or(0);
    let y2 = if m <= 2 { y - 1 } else { y };
    let era = y2.div_euclid(400);
    let yoe = y2 - era * 400;
    let doy = (153 * (m + if m > 2 { -3 } else { 9 }) + 2) / 5 + d - 1;
    Some((era * 146097 + yoe * 365 + yoe / 4 - yoe / 100 + doy - 719468) * 86400 + secs)
}

pub fn iso(t: i64) -> String {
    let (days, s) = (t.div_euclid(86400) + 719468, t.rem_euclid(86400));
    let era = days.div_euclid(146097);
    let doe = days - era * 146097;
    let yoe = (doe - doe / 1460 + doe / 36524 - doe / 146096) / 365;
    let doy = doe - (365 * yoe + yoe / 4 - yoe / 100);
    let mp = (5 * doy + 2) / 153;
    let m = if mp < 10 { mp + 3 } else { mp - 9 };
    let y = yoe + era * 400 + i64::from(m <= 2);
    format!("{y:04}-{m:02}-{:02}T{:02}:{:02}:{:02}Z", doy - (153 * mp + 2) / 5 + 1, s / 3600, s % 3600 / 60, s % 60)
}

fn list(v: &Value) -> Vec<String> {
    v.as_str().and_then(|s| serde_json::from_str(s).ok()).unwrap_or_default()
}

pub fn parse_market(m: &Value) -> Option<Market> {
    let s = |k: &str| m[k].as_str();
    let q = s("question")?.to_string();
    let kind = s("feeType").unwrap_or("nofee").split("_fees").next()?.to_string();
    let cat = if kind.starts_with("crypto") && q.to_lowercase().contains("up or down") { "crypto-updown".into() } else { kind };
    let toks: [String; 2] = list(&m["clobTokenIds"]).try_into().ok()?;
    let prices = list(&m["outcomePrices"]);
    let closed = m["closed"].as_bool().unwrap_or(false);
    let pay0 = prices.first().and_then(|p| p.parse::<f64>().ok()).filter(|p| closed && [0.0, 0.5, 1.0].contains(p));
    Some(Market {
        cond: s("conditionId")?.into(),
        event: m["events"][0]["id"].as_str().unwrap_or(s("conditionId")?).into(),
        end: s("gameStartTime").and_then(epoch).or_else(|| s("endDate").and_then(epoch))?,
        close: s("closedTime").and_then(epoch).unwrap_or(0),
        fee: if m["feesEnabled"].as_bool() == Some(false) { 0.0 } else { m["feeSchedule"]["rate"].as_f64().unwrap_or(0.0) },
        q, cat, pay0, toks,
    })
}

pub fn parse_print(r: &Value) -> Option<Print> {
    let (i, p) = (r["outcome_index"].as_u64()? as u8, r["price"].as_f64()?);
    let buy = r["side"].as_str()? == "BUY";
    if i > 1 { return None; }
    Some(Print { t: r["timestamp"].as_i64()?, x: if buy { i } else { 1 - i }, p: if buy { p } else { ((1.0 - p) * 1e6).round() / 1e6 }, sz: r["size"].as_f64()? })
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    #[test]
    fn dates_round_trip() {
        assert_eq!(epoch("2026-12-23T02:45:35Z"), Some(1797993935));
        assert_eq!(epoch("2026-12-23 02:45:35.119+00"), Some(1797993935));
        for t in [0, 951782400, 1709164800, 1797993935] { assert_eq!(epoch(&iso(t)), Some(t)); }
        assert_eq!(epoch("bad"), None);
    }

    #[test]
    fn selling_one_side_is_buying_the_other() {
        let r = |side: &str| json!({"outcome_index":0,"price":0.03,"side":side,"timestamp":5,"size":10.0});
        assert_eq!(parse_print(&r("SELL")), Some(Print { t: 5, x: 1, p: 0.97, sz: 10.0 }));
        assert_eq!(parse_print(&r("BUY")), Some(Print { t: 5, x: 0, p: 0.03, sz: 10.0 }));
    }

    #[test]
    fn open_market_never_shows_a_payout() {
        let mut m = json!({"question":"Bitcoin Up or Down","conditionId":"0x1","clobTokenIds":"[\"1\",\"2\"]","outcomePrices":"[\"1\",\"0\"]",
            "endDate":"2026-12-23T02:45:00Z","feeType":"crypto_fees_v2","feeSchedule":{"rate":0.07},"closed":false});
        let a = parse_market(&m).unwrap();
        assert_eq!((a.pay0, a.cat.as_str(), a.fee), (None, "crypto-updown", 0.07));
        m["closed"] = json!(true);
        assert_eq!(parse_market(&m).unwrap().pay0, Some(1.0));
    }
}
