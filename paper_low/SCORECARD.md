# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 08:02 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1526 | 0 | 93% | 98% |
| 0.0 s after sending | 1526 | 0 | 96% | 98% |
| 0.1 s after sending | 1526 | 0 | 93% | 98% |
| 0.25 s after sending | 1526 | 0 | 93% | 98% |
| 0.5 s after sending | 1526 | 0 | 91% | 98% |
| 1.0 s after sending | 1526 | 0 | 86% | 95% |
| 2.0 s after sending | 1526 | 587 | 47% | 53% |
| 4.0 s after sending | 1526 | 102,254 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1283 windows, from a later HTTP look in 243.

Windows: cancelled 110, kept 1416.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1134 | 21 | 1111 (0) | $575.24 | $+421.09 | +73.2% | +22% to +125% |
| Main with 5 shares | 1134 | 21 | 1111 (0) | $57.65 | $+47.35 | +82.1% | +34% to +130% |
| Every window, real place in the queue | 1233 | 23 | 1204 (0) | $623.74 | $+472.59 | +75.8% | +29% to +131% |
| Every window, always first (ideal, not reachable) | 1233 | 24 | 1207 (0) | $625.85 | $+482.08 | +77.0% | +33% to +130% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
