# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 05:32 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1496 | 0 | 93% | 98% |
| 0.0 s after sending | 1496 | 0 | 96% | 98% |
| 0.1 s after sending | 1496 | 0 | 93% | 98% |
| 0.25 s after sending | 1496 | 0 | 93% | 98% |
| 0.5 s after sending | 1496 | 0 | 91% | 98% |
| 1.0 s after sending | 1496 | 0 | 86% | 95% |
| 2.0 s after sending | 1496 | 675 | 47% | 53% |
| 4.0 s after sending | 1496 | 102,249 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1256 windows, from a later HTTP look in 240.

Windows: cancelled 109, kept 1387.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1108 | 21 | 1085 (0) | $562.24 | $+434.09 | +77.2% | +30% to +129% |
| Main with 5 shares | 1108 | 21 | 1085 (0) | $56.35 | $+48.65 | +86.3% | +37% to +132% |
| Every window, real place in the queue | 1203 | 23 | 1174 (0) | $608.74 | $+487.59 | +80.1% | +39% to +132% |
| Every window, always first (ideal, not reachable) | 1203 | 24 | 1177 (0) | $610.85 | $+497.08 | +81.4% | +43% to +133% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
