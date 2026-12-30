# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 04:37 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1485 | 0 | 93% | 98% |
| 0.0 s after sending | 1485 | 0 | 96% | 98% |
| 0.1 s after sending | 1485 | 0 | 93% | 98% |
| 0.25 s after sending | 1485 | 0 | 93% | 98% |
| 0.5 s after sending | 1485 | 0 | 91% | 98% |
| 1.0 s after sending | 1485 | 0 | 86% | 95% |
| 2.0 s after sending | 1485 | 684 | 47% | 53% |
| 4.0 s after sending | 1485 | 102,233 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1245 windows, from a later HTTP look in 240.

Windows: cancelled 109, kept 1376.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1098 | 21 | 1075 (0) | $557.24 | $+439.09 | +78.8% | +32% to +129% |
| Main with 5 shares | 1098 | 21 | 1075 (0) | $55.85 | $+49.15 | +88.0% | +38% to +132% |
| Every window, real place in the queue | 1192 | 23 | 1163 (0) | $603.24 | $+493.09 | +81.7% | +42% to +134% |
| Every window, always first (ideal, not reachable) | 1192 | 24 | 1166 (0) | $605.35 | $+502.58 | +83.0% | +46% to +135% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
