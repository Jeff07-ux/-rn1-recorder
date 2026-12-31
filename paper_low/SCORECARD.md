# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 11:07 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1851 | 0 | 93% | 98% |
| 0.0 s after sending | 1851 | 0 | 96% | 99% |
| 0.1 s after sending | 1851 | 0 | 93% | 98% |
| 0.25 s after sending | 1851 | 0 | 93% | 98% |
| 0.5 s after sending | 1851 | 0 | 92% | 98% |
| 1.0 s after sending | 1851 | 0 | 87% | 96% |
| 2.0 s after sending | 1851 | 78 | 50% | 57% |
| 4.0 s after sending | 1851 | 102,376 | 2% | 3% |

Middle values: round trip 110 ms, order sent 20.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1577 windows, from a later HTTP look in 274.

Windows: cancelled 128, kept 1723.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1444 | 26 | 1416 (0) | $732.06 | $+446.90 | +61.0% | +20% to +107% |
| Main with 5 shares | 1444 | 26 | 1416 (0) | $73.40 | $+56.60 | +77.1% | +37% to +117% |
| Every window, real place in the queue | 1558 | 28 | 1524 (0) | $788.06 | $+490.90 | +62.3% | +21% to +113% |
| Every window, always first (ideal, not reachable) | 1558 | 29 | 1527 (0) | $790.18 | $+500.38 | +63.3% | +21% to +112% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
