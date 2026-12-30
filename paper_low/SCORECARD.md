# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 10:32 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1556 | 0 | 93% | 98% |
| 0.0 s after sending | 1556 | 0 | 96% | 98% |
| 0.1 s after sending | 1556 | 0 | 93% | 98% |
| 0.25 s after sending | 1556 | 0 | 93% | 98% |
| 0.5 s after sending | 1556 | 0 | 91% | 98% |
| 1.0 s after sending | 1556 | 0 | 86% | 95% |
| 2.0 s after sending | 1556 | 580 | 47% | 53% |
| 4.0 s after sending | 1556 | 102,272 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1307 windows, from a later HTTP look in 249.

Windows: cancelled 114, kept 1442.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1163 | 23 | 1138 (0) | $590.29 | $+461.09 | +78.1% | +36% to +127% |
| Main with 5 shares | 1163 | 23 | 1138 (0) | $59.20 | $+55.80 | +94.3% | +47% to +140% |
| Every window, real place in the queue | 1263 | 25 | 1232 (0) | $639.29 | $+512.09 | +80.1% | +43% to +132% |
| Every window, always first (ideal, not reachable) | 1263 | 26 | 1235 (0) | $641.40 | $+521.58 | +81.3% | +47% to +131% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
