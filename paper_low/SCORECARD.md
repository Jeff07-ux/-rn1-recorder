# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 11:56 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1573 | 0 | 93% | 98% |
| 0.0 s after sending | 1573 | 0 | 96% | 98% |
| 0.1 s after sending | 1573 | 0 | 93% | 98% |
| 0.25 s after sending | 1573 | 0 | 93% | 98% |
| 0.5 s after sending | 1573 | 0 | 91% | 98% |
| 1.0 s after sending | 1573 | 0 | 86% | 95% |
| 2.0 s after sending | 1573 | 484 | 48% | 54% |
| 4.0 s after sending | 1573 | 102,283 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1322 windows, from a later HTTP look in 251.

Windows: cancelled 114, kept 1459.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1179 | 23 | 1154 (0) | $598.29 | $+453.09 | +75.7% | +33% to +125% |
| Main with 5 shares | 1179 | 23 | 1154 (0) | $60.00 | $+55.00 | +91.7% | +45% to +133% |
| Every window, real place in the queue | 1280 | 25 | 1249 (0) | $647.79 | $+503.59 | +77.7% | +39% to +131% |
| Every window, always first (ideal, not reachable) | 1280 | 26 | 1252 (0) | $649.90 | $+513.08 | +78.9% | +42% to +130% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
