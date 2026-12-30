# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 03:07 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1467 | 0 | 93% | 98% |
| 0.0 s after sending | 1467 | 0 | 96% | 98% |
| 0.1 s after sending | 1467 | 0 | 93% | 98% |
| 0.25 s after sending | 1467 | 0 | 93% | 98% |
| 0.5 s after sending | 1467 | 0 | 91% | 98% |
| 1.0 s after sending | 1467 | 0 | 86% | 95% |
| 2.0 s after sending | 1467 | 751 | 47% | 53% |
| 4.0 s after sending | 1467 | 102,231 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1227 windows, from a later HTTP look in 240.

Windows: cancelled 109, kept 1358.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1080 | 20 | 1058 (0) | $547.87 | $+412.15 | +75.2% | +21% to +128% |
| Main with 5 shares | 1080 | 20 | 1058 (0) | $54.90 | $+45.10 | +82.1% | +29% to +132% |
| Every window, real place in the queue | 1174 | 22 | 1146 (0) | $593.87 | $+466.15 | +78.5% | +32% to +132% |
| Every window, always first (ideal, not reachable) | 1174 | 23 | 1149 (0) | $595.99 | $+475.63 | +79.8% | +35% to +133% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
