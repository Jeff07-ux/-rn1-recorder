//! The real-world check: is the outcome also near-certain according to the source that decides the market?
//!
//! Crypto: Binance prices and recent volatility. Weather: airport reports (METAR) and how much the daily high or low
//! still moved after the same local hour last winter. Both use only data that was public at the decision time.
//! `None` means "cannot be checked", never "safe".
use crate::api::*;
use anyhow::Result;
use std::{collections::{BTreeMap, HashMap}, fs, path::Path};

pub const SPOT: &str = "https://data-api.binance.vision/api/v3/klines";
/// Our own estimate must beat the full cost by this much before the check says yes.
pub const MARGIN: f64 = 0.01;
/// Reports reach the public feed 1 to 9 minutes after the observation (measured on 2026-12-20). Assume the worst.
pub const METAR_DELAY: i64 = 540;

#[derive(Clone, Debug, PartialEq)]
pub enum Claim {
    UpDown { sym: String, secs: i64 },
    /// Final price inside [lo, hi).
    Final { sym: String, lo: f64, hi: f64 },
    Touch { sym: String, level: f64 },
    /// Rounded daily high (or low) inside lo..=hi, in the market's own unit.
    Temp { city: String, high: bool, lo: i64, hi: i64, fahrenheit: bool, date: (i64, i64) },
}

fn symbol(q: &str) -> Option<String> {
    [("bitcoin", "BTC"), ("ethereum", "ETH"), ("solana", "SOL"), ("xrp", "XRP"), ("dogecoin", "DOGE"), ("bnb", "BNB"), ("hyperliquid", "HYPE"), ("hype ", "HYPE"), ("zcash", "ZEC")]
        .iter().find(|(n, _)| q.contains(n)).map(|(_, s)| format!("{s}USDT"))
}

fn money(w: &str) -> Option<f64> {
    let w = w.trim_matches(|c: char| !c.is_ascii_alphanumeric()).to_lowercase().replace(',', "");
    let (n, mul) = match w.strip_suffix('k') { Some(n) => (n.to_string(), 1e3), None => match w.strip_suffix('m') { Some(n) => (n.to_string(), 1e6), None => (w, 1.0) } };
    n.parse::<f64>().ok().map(|v| v * mul)
}

/// "4:00PM" to minutes after midnight.
fn clock(s: &str) -> Option<i64> {
    let s = s.trim().to_uppercase();
    let pm = s.ends_with("PM");
    if !pm && !s.ends_with("AM") { return None; }
    let mut it = s[..s.len() - 2].split(':');
    let h: i64 = it.next()?.parse().ok()?;
    let m: i64 = it.next().map_or(Some(0), |x| x.parse().ok())?;
    Some((h % 12 + if pm { 12 } else { 0 }) * 60 + m)
}

fn month_day(q: &str) -> Option<(i64, i64)> {
    const M: [&str; 12] = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"];
    let w: Vec<&str> = q.split_whitespace().collect();
    w.windows(2).find_map(|p| Some((M.iter().position(|m| *m == p[0])? as i64 + 1, p[1].trim_matches(|c: char| !c.is_ascii_digit()).parse().ok()?)))
}

pub fn parse_claim(question: &str) -> Option<Claim> {
    let q = question.to_lowercase();
    if let Some(at) = q.find(" temperature in ") {
        let high = q[..at].ends_with("highest");
        if !high && !q[..at].ends_with("lowest") { return None; }
        let rest = &question[at + 16..];
        let (city, tail) = rest.split_once(" be ").or_else(|| rest.split_once(" between "))?;
        let city = city.trim_end_matches(" be").to_string();
        let unit = tail.find('\u{b0}')?;
        let range = tail[..unit].trim().trim_start_matches("between ");
        let fahrenheit = tail[unit..].starts_with("\u{b0}F");
        let (after, date) = (tail[unit..].to_lowercase(), month_day(&q)?);
        let second = after.split_once(" and ").and_then(|(_, r)| r.split('\u{b0}').next()?.trim().parse::<i64>().ok());
        let (lo, hi) = if let (Ok(lo), Some(hi)) = (range.parse::<i64>(), second) {
            (lo, hi)
        } else if let Ok(v) = range.parse::<i64>() {
            if after.contains("or higher") { (v, i64::MAX) } else if after.contains("or below") { (i64::MIN, v) } else { (v, v) }
        } else {
            let cut = range[1..].find('-')? + 1;
            (range[..cut].parse().ok()?, range[cut + 1..].parse().ok()?)
        };
        return Some(Claim::Temp { city, high, lo, hi, fahrenheit, date });
    }
    let sym = symbol(&q)?;
    if q.contains("up or down") {
        let secs = match q.rsplit_once(", ") {
            Some((_, w)) => match w.trim_end_matches(" et").split_once('-') {
                Some((a, b)) => (clock(b)? - clock(a)?).rem_euclid(1440) * 60,
                None => { clock(w.trim_end_matches(" et"))?; 3600 }
            },
            None if q.contains("up or down on ") => 86400,
            None => return None,
        };
        return (secs > 0).then_some(Claim::UpDown { sym, secs });
    }
    let after = |k: &str| q.split_once(k).and_then(|(_, r)| r.split_whitespace().next().and_then(money));
    if let Some(v) = after(" above ").or_else(|| after(" greater than ")) { return Some(Claim::Final { sym, lo: v, hi: f64::INFINITY }); }
    if let Some(v) = after(" less than ").or_else(|| after(" below ")) { return Some(Claim::Final { sym, lo: 0.0, hi: v }); }
    if let Some(lo) = after(" between ") { return Some(Claim::Final { sym, lo, hi: after(" and ")? }); }
    after(" reach ").or_else(|| after(" dip to ")).map(|level| Claim::Touch { sym, level })
}

/// Student t with 4 degrees of freedom, scaled to variance 1. Big moves are more common than a bell curve says.
pub fn cdf(z: f64) -> f64 {
    let t = z.clamp(-1e6, 1e6) * std::f64::consts::SQRT_2;
    let s = 1.0 + t * t / 4.0;
    0.5 + 0.375 * t / s.sqrt() * (1.0 - t * t / s / 12.0)
}

/// Closing prices at a fixed step. `t[i]` is the moment the close was known.
#[derive(Clone, Debug, Default)]
pub struct Bars { pub t: Vec<i64>, pub c: Vec<f64> }

impl Bars {
    /// Volatility per root second from moves over `step` bars.
    pub fn vol(&self, step: usize) -> Option<f64> {
        let r: Vec<(f64, f64)> = (step..self.c.len()).step_by(step).map(|i| ((self.c[i] / self.c[i - step]).ln(), (self.t[i] - self.t[i - step]) as f64)).collect();
        (r.len() >= 20).then(|| (r.iter().map(|x| x.0 * x.0).sum::<f64>() / r.iter().map(|x| x.1).sum::<f64>()).sqrt())
    }
    fn mean_between(&self, a: i64, b: i64) -> Option<f64> {
        let v: Vec<f64> = self.t.iter().zip(&self.c).filter(|(t, _)| **t > a && **t <= b).map(|(_, c)| *c).collect();
        (!v.is_empty()).then(|| v.iter().sum::<f64>() / v.len() as f64)
    }
}

/// Chance that the closing 60-second average is at or above the opening one.
pub fn p_up(open: f64, fast: &Bars, vol: f64, now: i64, end: i64) -> Option<f64> {
    let last = *fast.c.last()?;
    let left = end - now;
    let (mean, var_secs) = if left >= 60 { (last, (left - 60) as f64 + 20.0) } else {
        let left = left.max(0) as f64;
        let done = fast.mean_between(end - 60, now).unwrap_or(last);
        ((done * (60.0 - left) + last * left) / 60.0, left.powi(3) / 10800.0)
    };
    // Binance and the deciding feed never agree exactly: 2 basis points of extra doubt.
    let sd = (vol * vol * var_secs + 4e-8).sqrt();
    Some(cdf((mean / open).ln() / sd))
}

pub fn p_final(last: f64, vol: f64, secs: i64, lo: f64, hi: f64) -> f64 {
    let sd = (vol * vol * secs.max(0) as f64 + 1e-8).sqrt();
    let above = |k: f64| if k <= 0.0 { 1.0 } else if k.is_infinite() { 0.0 } else { cdf((last / k).ln() / sd) };
    (above(lo) - above(hi)).clamp(0.0, 1.0)
}

pub fn p_touch(last: f64, vol: f64, secs: i64, level: f64) -> f64 {
    let sd = (vol * vol * secs.max(0) as f64 + 1e-8).sqrt();
    (2.0 * cdf(-(level / last).ln().abs() / sd)).min(1.0)
}

pub async fn bars(http: &reqwest::Client, lim: &Limiter, sym: &str, interval: &str, step: i64, from: i64, to: i64) -> Result<Bars> {
    let q = [("symbol", sym.to_string()), ("interval", interval.into()), ("startTime", (from * 1000).to_string()), ("endTime", (to * 1000 - 1).to_string()), ("limit", "1000".into())];
    let v = get(http, lim, SPOT, &q).await?;
    let mut b = Bars::default();
    for r in v.as_array().into_iter().flatten() {
        if let (Some(t), Some(c)) = (r[0].as_i64(), r[4].as_str().and_then(|s| s.parse::<f64>().ok())) {
            // Only bars that were finished at `to`.
            if t / 1000 + step <= to { b.t.push(t / 1000 + step); b.c.push(c); }
        }
    }
    Ok(b)
}

/// Our own chance that outcome 0 (Yes / Up) wins, using only data known at `now`.
pub async fn estimate(http: &reqwest::Client, lim: &Limiter, wx: &Weather, m: &Market, now: i64) -> Result<Option<f64>> {
    let Some(claim) = parse_claim(&m.q) else { return Ok(None) };
    Ok(match claim {
        Claim::Temp { .. } => wx.estimate(&claim, m.end, now),
        Claim::UpDown { sym, secs } => {
            let start = m.end - secs;
            if now <= start + 5 || now >= m.end { return Ok(None); }
            let fast = bars(http, lim, &sym, "1s", 1, now - 990, now).await?;
            let open = if start - 60 >= now - 990 { fast.mean_between(start - 60, start) } else { bars(http, lim, &sym, "1s", 1, start - 60, start).await?.mean_between(start - 60, start) };
            // Ten-second moves: one-second moves overstate volatility.
            let mut vol = fast.vol(10);
            if m.end - now > 1800 { vol = bars(http, lim, &sym, "5m", 300, now - 86400, now).await?.vol(1).or(vol); }
            match (open, vol) { (Some(o), Some(v)) => p_up(o, &fast, v, now, m.end), _ => None }
        }
        Claim::Final { ref sym, .. } | Claim::Touch { ref sym, .. } => {
            if now >= m.end { return Ok(None); }
            let slow = bars(http, lim, sym, "5m", 300, now - 86400, now).await?;
            let fast = bars(http, lim, sym, "1m", 60, now - 7200, now).await?;
            let (Some(&last), Some(a), Some(b)) = (fast.c.last(), slow.vol(1), fast.vol(1)) else { return Ok(None) };
            let vol = if m.end - now > 7200 { a } else { a.max(b) };
            Some(match claim {
                Claim::Final { lo, hi, .. } => p_final(last, vol, m.end - now, lo, hi),
                Claim::Touch { level, .. } => p_touch(last, vol, m.end - now, level),
                _ => unreachable!(),
            })
        }
    })
}

/// Temperature of a routine report in tenths of a degree C.
pub fn metar_temp(raw: &str) -> Option<i64> {
    if raw.trim_start().starts_with("SPECI") { return None; }
    let num = |s: &str| s.parse::<i64>().ok();
    let (body, rmk) = raw.split_once(" RMK ").unwrap_or((raw, ""));
    for w in rmk.split_whitespace() {
        if w.len() == 9 && w.starts_with('T') && w[1..].bytes().all(|b| b.is_ascii_digit()) {
            let v = num(&w[2..5])?;
            return Some(if &w[1..2] == "1" { -v } else { v });
        }
    }
    body.split_whitespace().find_map(|w| {
        let (a, b) = w.split_once('/')?;
        let digits = |s: &str| { let s = s.trim_start_matches('M'); s.len() == 2 && s.bytes().all(|c| c.is_ascii_digit()) };
        if !digits(a) || !(b.is_empty() || digits(b) || b == "//") { return None; }
        let v = num(a.trim_start_matches('M'))? * 10;
        Some(if a.starts_with('M') { -v } else { v })
    })
}

/// Market rounding: nearest whole degree, half goes up. Fahrenheit is converted first.
pub fn whole(tenths: i64, fahrenheit: bool) -> i64 {
    let v = if fahrenheit { tenths as f64 * 0.18 + 32.0 } else { tenths as f64 / 10.0 };
    (v + 0.5 + 1e-9).floor() as i64
}

#[derive(Default)]
pub struct Weather {
    /// Assumed publication delay. Past data: METAR_DELAY. Live: 0, because a report we hold is public by definition.
    pub delay: i64,
    pub city: HashMap<String, (String, i64)>,
    pub obs: HashMap<String, Vec<(i64, i64)>>,
    /// (high?, local half hour) to (distance of the last reading from the day's extreme, extra move until midnight).
    rises: HashMap<(bool, i64), Vec<(i64, i64)>>,
}

pub fn read_obs(text: &str) -> Vec<(i64, i64)> {
    let mut v: Vec<(i64, i64)> = text.lines().filter_map(|l| { let mut c = l.splitn(3, ','); c.next()?; Some((epoch(c.next()?)?, metar_temp(c.next()?)?)) }).collect();
    v.sort(); v.dedup_by_key(|o| o.0); v
}

impl Weather {
    pub fn load(root: &Path, dir: &Path) -> Self {
        let mut w = Self { delay: METAR_DELAY, ..Self::default() };
        for l in fs::read_to_string(root.join("stations.csv")).unwrap_or_default().lines().skip(1) {
            let c: Vec<&str> = l.trim().split(',').collect();
            if let [city, st, off] = c[..] { w.city.insert(city.into(), (st.into(), off.parse().unwrap_or(0))); }
        }
        let offs: BTreeMap<String, i64> = w.city.values().cloned().collect();
        for (st, off) in offs {
            let f = |k: &str| fs::read_to_string(dir.join("wx").join(format!("{st}_{k}.csv"))).map(|t| read_obs(&t)).unwrap_or_default();
            w.learn(&f("past"), off);
            let now = f("now");
            w.obs.insert(st, now);
        }
        w
    }

    /// Read the newest reports from the official feed. It returns at most 400 rows, so ask for few stations at a time.
    pub async fn refresh(&mut self, http: &reqwest::Client, lim: &Limiter, hours: i64) -> Result<usize> {
        let mut st: Vec<String> = self.city.values().map(|c| c.0.clone()).collect();
        st.sort(); st.dedup();
        let mut n = 0;
        for c in st.chunks((180 / hours).clamp(4, 60) as usize) {
            let v = get(http, lim, "https://aviationweather.gov/api/data/metar", &[("ids", c.join(",")), ("format", "json".into()), ("hours", hours.to_string())]).await?;
            for r in v.as_array().into_iter().flatten() {
                let (Some(id), Some(t), Some(raw)) = (r["icaoId"].as_str(), r["obsTime"].as_i64(), r["rawOb"].as_str()) else { continue };
                let Some(temp) = metar_temp(raw) else { continue };
                let o = self.obs.entry(id.into()).or_default();
                match o.binary_search_by_key(&t, |x| x.0) { Ok(i) => o[i].1 = temp, Err(i) => { o.insert(i, (t, temp)); n += 1; } }
            }
        }
        Ok(n)
    }

    /// Learn from last winter only, so no tested day teaches the model.
    pub fn learn(&mut self, obs: &[(i64, i64)], off: i64) {
        let mut days: BTreeMap<i64, Vec<(i64, i64)>> = BTreeMap::new();
        for (t, v) in obs { days.entry((t + off).div_euclid(86400)).or_default().push(((t + off).rem_euclid(86400), *v)); }
        for d in days.values().filter(|d| d.len() >= 20) {
            for high in [true, false] {
                let sign = if high { 1 } else { -1 };
                let end = d.iter().map(|o| o.1 * sign).max().unwrap_or(0);
                let mut best = i64::MIN;
                for (s, v) in d {
                    best = best.max(v * sign);
                    self.rises.entry((high, s / 1800)).or_default().push((best - v * sign, end - best));
                }
            }
        }
    }

    pub fn estimate(&self, c: &Claim, end: i64, now: i64) -> Option<f64> {
        let Claim::Temp { city, high, lo, hi, fahrenheit, date } = c else { return None };
        let (st, off) = self.city.get(city)?;
        let year: i64 = iso(end)[..4].parse().ok()?;
        let day0 = epoch(&format!("{year:04}-{:02}-{:02}T00:00:00Z", date.0, date.1))? - off;
        let seen: Vec<&(i64, i64)> = self.obs.get(st)?.iter().filter(|o| o.0 >= day0 && o.0 < day0 + 86400 && o.0 + self.delay <= now).collect();
        let (t, v) = **seen.last()?;
        let sign = if *high { 1 } else { -1 };
        let best = seen.iter().map(|o| o.1 * sign).max()?;
        // Missing reports could hide a higher or lower reading.
        if seen.windows(2).any(|w| w[1].0 - w[0].0 > 3 * 3600) || seen[0].0 - day0 > 3 * 3600 || now - t > 3 * 3600 + self.delay { return None; }
        let inside = |x: i64| { let w = whole(x * sign, *fahrenheit); w >= *lo && w <= *hi };
        if now >= day0 + 86400 + METAR_DELAY.max(self.delay) { return Some(if inside(best) { 0.999 } else { 0.001 }); }
        let (slot, gap) = ((t - day0) / 1800, best - v * sign);
        let mut like: Vec<i64> = vec![];
        for width in [5, 10, 20, 40] {
            like = (slot - 1..=slot + 1).filter_map(|s| self.rises.get(&(*high, s))).flatten().filter(|r| (r.0 - gap).abs() <= width).map(|r| r.1).collect();
            if like.len() >= 300 { break; }
        }
        if like.len() < 100 { return None; }
        let yes = like.iter().filter(|r| inside(best + **r)).count() as f64;
        Some((yes + 0.5) / (like.len() as f64 + 1.0))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reads_the_real_question_forms() {
        let s = |x: &str| x.to_string();
        assert_eq!(parse_claim("Bitcoin Up or Down - December 19, 8:00PM-12:00AM ET"), Some(Claim::UpDown { sym: s("BTCUSDT"), secs: 14400 }));
        assert_eq!(parse_claim("Solana Up or Down - December 18, 11:55AM-12:00PM ET"), Some(Claim::UpDown { sym: s("SOLUSDT"), secs: 300 }));
        assert_eq!(parse_claim("XRP Up or Down - December 18, 3PM ET"), Some(Claim::UpDown { sym: s("XRPUSDT"), secs: 3600 }));
        assert_eq!(parse_claim("Gold Up or Down - December 18, 12:00AM-1:00AM ET"), None);
        assert_eq!(parse_claim("Bitcoin above 46,800 on December 18, 1AM ET?"), Some(Claim::Final { sym: s("BTCUSDT"), lo: 46800.0, hi: f64::INFINITY }));
        assert_eq!(parse_claim("Will the price of Bitcoin be between $38,000 and $40,000 on December 17?"), Some(Claim::Final { sym: s("BTCUSDT"), lo: 38000.0, hi: 40000.0 }));
        assert_eq!(parse_claim("Will Bitcoin dip to $77,500 in November?"), Some(Claim::Touch { sym: s("BTCUSDT"), level: 77500.0 }));
        let t = |q: &str| match parse_claim(q) { Some(Claim::Temp { city, high, lo, hi, fahrenheit, date }) => (city, high, lo, hi, fahrenheit, date), x => panic!("{q}: {x:?}") };
        assert_eq!(t("Will the highest temperature in Toronto be 18\u{b0}C on November 30?"), (s("Toronto"), true, 18, 18, false, (11, 30)));
        assert_eq!(t("Will the lowest temperature in Munich be -5\u{b0}C or below on December 15?"), (s("Munich"), false, i64::MIN, -5, false, (12, 15)));
        assert_eq!(t("Will the highest temperature in Austin be between 54-55\u{b0}F on December 17?"), (s("Austin"), true, 54, 55, true, (12, 17)));
        assert_eq!(t("Will the highest temperature in San Francisco be between 50\u{b0}F and 51\u{b0}F on December 23?"), (s("San Francisco"), true, 50, 51, true, (12, 23)));
        assert_eq!(t("Will the lowest temperature in Chicago be between -3--2\u{b0}F on December 17?"), (s("Chicago"), false, -3, -2, true, (12, 17)));
        assert_eq!(t("Will the highest temperature in Seoul (Incheon) be 7\u{b0}C or higher on December 17?"), (s("Seoul (Incheon)"), true, 7, i64::MAX, false, (12, 17)));
    }

    #[test]
    fn reads_reports_like_the_market_rules() {
        assert_eq!(metar_temp("KLGA 181851Z 27005KT 10SM FEW060 08/M04 A2992 RMK AO2 SLP131 T00831044 $"), Some(83));
        assert_eq!(metar_temp("EPWA 142000Z 26010KT 9999 BKN016 M01/M03 Q1020 BECMG BKN014"), Some(-10));
        assert_eq!(metar_temp("SPECI EPWA 142010Z 26010KT 05/03 Q1020"), None);
        assert_eq!(metar_temp("RJTT 010000Z 1/2SM R16/0600 05/03 Q1020"), Some(50));
        assert_eq!((whole(165, false), whole(-85, false), whole(-17, false), whole(139, true)), (17, -8, -2, 57));
    }

    #[test]
    fn chances_make_sense() {
        assert!((cdf(0.0) - 0.5).abs() < 1e-12 && (cdf(1.5) + cdf(-1.5) - 1.0).abs() < 1e-12 && cdf(3.0) < 0.9987 && cdf(3.0) > 0.98 && cdf(1e6) <= 1.0);
        assert!(p_final(100.0, 1e-4, 3600, 90.0, f64::INFINITY) > 0.99);
        assert!(p_touch(100.0, 1e-4, 3600, 101.0) > p_touch(100.0, 1e-4, 3600, 103.0));
        assert_eq!(p_touch(100.0, 1e-4, 3600, 100.0), 1.0);
        let fast = Bars { t: (941..=970).collect(), c: vec![101.0; 30] };
        assert!(p_up(100.0, &fast, 1e-4, 970, 1000).unwrap() > 0.99);
        assert!(p_up(102.0, &fast, 1e-4, 970, 1000).unwrap() < 0.01);
    }

    #[test]
    fn weather_uses_only_reports_already_public() {
        let mut w = Weather { delay: METAR_DELAY, ..Weather::default() };
        w.city.insert("X".into(), ("XXXX".into(), 0));
        // Every learning day: 0 degrees at night, 10 at noon, 5 in the evening.
        let day = |d: i64| (0..24).map(move |h| (d * 86400 + h * 3600, if h == 12 { 100 } else if h > 12 { 50 } else { 0 }));
        w.learn(&(0..200).flat_map(day).collect::<Vec<_>>(), 0);
        let d0 = epoch("2026-12-15T00:00:00Z").unwrap();
        w.obs.insert("XXXX".into(), day(d0 / 86400).collect());
        let c = |lo, hi| Claim::Temp { city: "X".into(), high: true, lo, hi, fahrenheit: false, date: (12, 15) };
        let at = |h: i64, s: i64| d0 + h * 3600 + s;
        assert!(w.estimate(&c(10, 10), d0, at(20, 0)).unwrap() > 0.99);
        assert!(w.estimate(&c(0, 0), d0, at(12, METAR_DELAY - 1)).unwrap() < 0.01, "noon report not public yet, the model expects the rise");
        assert!(w.estimate(&c(11, i64::MAX), d0, at(20, 0)).unwrap() < 0.01);
        assert_eq!(w.estimate(&c(10, 10), d0, d0 - 100), None, "day not started");
    }
}
