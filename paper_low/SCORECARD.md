# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 00:37 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1437 | 0 | 93% | 98% |
| 0.0 s after sending | 1437 | 0 | 96% | 98% |
| 0.1 s after sending | 1437 | 0 | 93% | 98% |
| 0.25 s after sending | 1437 | 0 | 93% | 98% |
| 0.5 s after sending | 1437 | 0 | 91% | 97% |
| 1.0 s after sending | 1437 | 0 | 86% | 95% |
| 2.0 s after sending | 1437 | 771 | 46% | 52% |
| 4.0 s after sending | 1437 | 102,223 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1205 windows, from a later HTTP look in 232.

Windows: cancelled 107, kept 1330.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1050 | 20 | 1028 (0) | $532.87 | $+427.15 | +80.2% | +30% to +132% |
| Main with 5 shares | 1050 | 20 | 1028 (0) | $53.40 | $+46.60 | +87.3% | +35% to +134% |
| Every window, real place in the queue | 1144 | 22 | 1116 (0) | $578.87 | $+481.15 | +83.1% | +41% to +142% |
| Every window, always first (ideal, not reachable) | 1144 | 23 | 1119 (0) | $580.99 | $+490.63 | +84.4% | +46% to +141% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
