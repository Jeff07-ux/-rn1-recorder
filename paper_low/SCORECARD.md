# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 06:42 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1798 | 0 | 93% | 98% |
| 0.0 s after sending | 1798 | 0 | 96% | 98% |
| 0.1 s after sending | 1798 | 0 | 93% | 98% |
| 0.25 s after sending | 1798 | 0 | 93% | 98% |
| 0.5 s after sending | 1798 | 0 | 92% | 98% |
| 1.0 s after sending | 1798 | 0 | 87% | 96% |
| 2.0 s after sending | 1798 | 156 | 50% | 56% |
| 4.0 s after sending | 1798 | 102,378 | 2% | 3% |

Middle values: round trip 110 ms, order sent 20.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1530 windows, from a later HTTP look in 268.

Windows: cancelled 124, kept 1674.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1396 | 25 | 1369 (0) | $707.56 | $+421.40 | +59.6% | +12% to +107% |
| Main with 5 shares | 1396 | 25 | 1369 (0) | $70.95 | $+54.05 | +76.2% | +28% to +117% |
| Every window, real place in the queue | 1505 | 27 | 1472 (0) | $761.06 | $+467.90 | +61.5% | +15% to +113% |
| Every window, always first (ideal, not reachable) | 1505 | 28 | 1475 (0) | $763.18 | $+477.38 | +62.6% | +16% to +113% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
