# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 01:37 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1449 | 0 | 93% | 98% |
| 0.0 s after sending | 1449 | 0 | 96% | 98% |
| 0.1 s after sending | 1449 | 0 | 93% | 98% |
| 0.25 s after sending | 1449 | 0 | 93% | 98% |
| 0.5 s after sending | 1449 | 0 | 91% | 98% |
| 1.0 s after sending | 1449 | 0 | 86% | 95% |
| 2.0 s after sending | 1449 | 757 | 47% | 53% |
| 4.0 s after sending | 1449 | 102,224 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1215 windows, from a later HTTP look in 234.

Windows: cancelled 108, kept 1341.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1062 | 20 | 1040 (0) | $538.87 | $+421.15 | +78.2% | +27% to +129% |
| Main with 5 shares | 1062 | 20 | 1040 (0) | $54.00 | $+46.00 | +85.2% | +34% to +132% |
| Every window, real place in the queue | 1156 | 22 | 1128 (0) | $584.87 | $+475.15 | +81.2% | +37% to +135% |
| Every window, always first (ideal, not reachable) | 1156 | 23 | 1131 (0) | $586.99 | $+484.63 | +82.6% | +42% to +137% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
