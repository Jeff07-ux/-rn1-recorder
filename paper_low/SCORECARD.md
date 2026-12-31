# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 16:32 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1916 | 0 | 93% | 98% |
| 0.0 s after sending | 1916 | 0 | 96% | 99% |
| 0.1 s after sending | 1916 | 0 | 93% | 98% |
| 0.25 s after sending | 1916 | 0 | 93% | 98% |
| 0.5 s after sending | 1916 | 0 | 92% | 98% |
| 1.0 s after sending | 1916 | 0 | 87% | 96% |
| 2.0 s after sending | 1916 | 0 | 51% | 57% |
| 4.0 s after sending | 1916 | 102,327 | 2% | 3% |

Middle values: round trip 111 ms, order sent 20.8 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1637 windows, from a later HTTP look in 279.

Windows: cancelled 132, kept 1784.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1506 | 27 | 1477 (0) | $763.19 | $+428.79 | +56.2% | +12% to +106% |
| Main with 5 shares | 1506 | 27 | 1477 (0) | $76.55 | $+58.45 | +76.4% | +39% to +114% |
| Every window, real place in the queue | 1623 | 29 | 1588 (0) | $820.69 | $+471.29 | +57.4% | +13% to +110% |
| Every window, always first (ideal, not reachable) | 1623 | 30 | 1591 (0) | $822.81 | $+480.77 | +58.4% | +14% to +109% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
