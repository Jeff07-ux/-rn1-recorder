# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 03:42 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1762 | 0 | 93% | 98% |
| 0.0 s after sending | 1762 | 0 | 96% | 98% |
| 0.1 s after sending | 1762 | 0 | 93% | 98% |
| 0.25 s after sending | 1762 | 0 | 93% | 98% |
| 0.5 s after sending | 1762 | 0 | 92% | 98% |
| 1.0 s after sending | 1762 | 0 | 87% | 96% |
| 2.0 s after sending | 1762 | 173 | 50% | 56% |
| 4.0 s after sending | 1762 | 102,357 | 2% | 3% |

Middle values: round trip 110 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1497 windows, from a later HTTP look in 265.

Windows: cancelled 122, kept 1640.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1360 | 25 | 1333 (0) | $689.56 | $+439.40 | +63.7% | +20% to +110% |
| Main with 5 shares | 1360 | 25 | 1333 (0) | $69.15 | $+55.85 | +80.8% | +40% to +121% |
| Every window, real place in the queue | 1469 | 27 | 1436 (0) | $743.06 | $+485.90 | +65.4% | +22% to +116% |
| Every window, always first (ideal, not reachable) | 1469 | 28 | 1439 (0) | $745.18 | $+495.38 | +66.5% | +24% to +117% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
