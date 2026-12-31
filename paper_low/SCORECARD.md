# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 13:37 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1881 | 0 | 93% | 98% |
| 0.0 s after sending | 1881 | 0 | 96% | 99% |
| 0.1 s after sending | 1881 | 0 | 93% | 98% |
| 0.25 s after sending | 1881 | 0 | 93% | 98% |
| 0.5 s after sending | 1881 | 0 | 92% | 98% |
| 1.0 s after sending | 1881 | 0 | 87% | 96% |
| 2.0 s after sending | 1881 | 0 | 50% | 57% |
| 4.0 s after sending | 1881 | 102,345 | 2% | 3% |

Middle values: round trip 110 ms, order sent 20.8 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1606 windows, from a later HTTP look in 275.

Windows: cancelled 129, kept 1752.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1473 | 27 | 1444 (0) | $746.69 | $+445.29 | +59.6% | +18% to +107% |
| Main with 5 shares | 1473 | 27 | 1444 (0) | $74.90 | $+60.10 | +80.2% | +43% to +119% |
| Every window, real place in the queue | 1588 | 29 | 1553 (0) | $803.19 | $+488.79 | +60.9% | +19% to +111% |
| Every window, always first (ideal, not reachable) | 1588 | 30 | 1556 (0) | $805.31 | $+498.27 | +61.9% | +20% to +112% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
