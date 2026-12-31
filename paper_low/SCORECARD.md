# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 23:27 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1998 | 0 | 93% | 98% |
| 0.0 s after sending | 1998 | 0 | 97% | 99% |
| 0.1 s after sending | 1998 | 0 | 93% | 98% |
| 0.25 s after sending | 1998 | 0 | 93% | 98% |
| 0.5 s after sending | 1998 | 0 | 92% | 98% |
| 1.0 s after sending | 1998 | 0 | 87% | 96% |
| 2.0 s after sending | 1998 | 0 | 51% | 58% |
| 4.0 s after sending | 1998 | 102,254 | 2% | 3% |

Middle values: round trip 112 ms, order sent 21.0 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1709 windows, from a later HTTP look in 289.

Windows: cancelled 139, kept 1859, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1587 | 27 | 1558 (0) | $803.69 | $+388.29 | +48.3% | -4% to +102% |
| Main with 5 shares | 1587 | 27 | 1558 (0) | $80.60 | $+54.40 | +67.5% | +19% to +112% |
| Every window, real place in the queue | 1706 | 29 | 1671 (0) | $862.19 | $+429.79 | +49.8% | -3% to +107% |
| Every window, always first (ideal, not reachable) | 1706 | 30 | 1674 (0) | $864.31 | $+439.27 | +50.8% | -2% to +109% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
