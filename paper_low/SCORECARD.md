# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 08:37 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1821 | 0 | 93% | 98% |
| 0.0 s after sending | 1821 | 0 | 96% | 99% |
| 0.1 s after sending | 1821 | 0 | 93% | 98% |
| 0.25 s after sending | 1821 | 0 | 93% | 98% |
| 0.5 s after sending | 1821 | 0 | 92% | 98% |
| 1.0 s after sending | 1821 | 0 | 87% | 96% |
| 2.0 s after sending | 1821 | 100 | 50% | 57% |
| 4.0 s after sending | 1821 | 102,393 | 2% | 3% |

Middle values: round trip 109 ms, order sent 20.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1550 windows, from a later HTTP look in 271.

Windows: cancelled 127, kept 1694.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1418 | 26 | 1390 (0) | $719.06 | $+459.90 | +64.0% | +25% to +108% |
| Main with 5 shares | 1418 | 26 | 1390 (0) | $72.10 | $+57.90 | +80.3% | +42% to +120% |
| Every window, real place in the queue | 1528 | 28 | 1494 (0) | $773.06 | $+505.90 | +65.4% | +25% to +116% |
| Every window, always first (ideal, not reachable) | 1528 | 29 | 1497 (0) | $775.18 | $+515.38 | +66.5% | +27% to +115% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
