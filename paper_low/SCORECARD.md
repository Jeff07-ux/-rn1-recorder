# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 15:57 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1621 | 0 | 93% | 98% |
| 0.0 s after sending | 1621 | 0 | 96% | 98% |
| 0.1 s after sending | 1621 | 0 | 93% | 98% |
| 0.25 s after sending | 1621 | 0 | 93% | 98% |
| 0.5 s after sending | 1621 | 0 | 91% | 98% |
| 1.0 s after sending | 1621 | 0 | 86% | 95% |
| 2.0 s after sending | 1621 | 474 | 48% | 54% |
| 4.0 s after sending | 1621 | 102,306 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.4 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1365 windows, from a later HTTP look in 256.

Windows: cancelled 117, kept 1504.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1225 | 23 | 1200 (0) | $621.29 | $+430.09 | +69.2% | +22% to +120% |
| Main with 5 shares | 1225 | 23 | 1200 (0) | $62.30 | $+52.70 | +84.6% | +40% to +130% |
| Every window, real place in the queue | 1328 | 25 | 1297 (0) | $671.79 | $+479.59 | +71.4% | +26% to +125% |
| Every window, always first (ideal, not reachable) | 1328 | 26 | 1300 (0) | $673.90 | $+489.08 | +72.6% | +29% to +125% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
