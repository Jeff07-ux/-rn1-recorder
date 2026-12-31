# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 02:47 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1751 | 0 | 93% | 98% |
| 0.0 s after sending | 1751 | 0 | 96% | 98% |
| 0.1 s after sending | 1751 | 0 | 93% | 98% |
| 0.25 s after sending | 1751 | 0 | 93% | 98% |
| 0.5 s after sending | 1751 | 0 | 92% | 98% |
| 1.0 s after sending | 1751 | 0 | 86% | 96% |
| 2.0 s after sending | 1751 | 184 | 49% | 56% |
| 4.0 s after sending | 1751 | 102,348 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1487 windows, from a later HTTP look in 264.

Windows: cancelled 122, kept 1629.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1349 | 25 | 1322 (0) | $684.06 | $+444.90 | +65.0% | +22% to +112% |
| Main with 5 shares | 1349 | 25 | 1322 (0) | $68.60 | $+56.40 | +82.2% | +42% to +122% |
| Every window, real place in the queue | 1458 | 27 | 1425 (0) | $737.56 | $+491.40 | +66.6% | +25% to +118% |
| Every window, always first (ideal, not reachable) | 1458 | 28 | 1428 (0) | $739.68 | $+500.88 | +67.7% | +25% to +118% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
