# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 15:27 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1615 | 0 | 93% | 98% |
| 0.0 s after sending | 1615 | 0 | 96% | 98% |
| 0.1 s after sending | 1615 | 0 | 93% | 98% |
| 0.25 s after sending | 1615 | 0 | 93% | 98% |
| 0.5 s after sending | 1615 | 0 | 91% | 98% |
| 1.0 s after sending | 1615 | 0 | 86% | 95% |
| 2.0 s after sending | 1615 | 484 | 48% | 54% |
| 4.0 s after sending | 1615 | 102,298 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.4 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1360 windows, from a later HTTP look in 255.

Windows: cancelled 116, kept 1499.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1219 | 23 | 1194 (0) | $618.29 | $+433.09 | +70.0% | +23% to +121% |
| Main with 5 shares | 1219 | 23 | 1194 (0) | $62.00 | $+53.00 | +85.5% | +41% to +130% |
| Every window, real place in the queue | 1322 | 25 | 1291 (0) | $668.79 | $+482.59 | +72.2% | +28% to +125% |
| Every window, always first (ideal, not reachable) | 1322 | 26 | 1294 (0) | $670.90 | $+492.08 | +73.3% | +31% to +126% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
