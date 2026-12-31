# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 19:27 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1950 | 0 | 93% | 98% |
| 0.0 s after sending | 1950 | 0 | 97% | 99% |
| 0.1 s after sending | 1950 | 0 | 93% | 98% |
| 0.25 s after sending | 1950 | 0 | 93% | 98% |
| 0.5 s after sending | 1950 | 0 | 92% | 98% |
| 1.0 s after sending | 1950 | 0 | 87% | 96% |
| 2.0 s after sending | 1950 | 0 | 51% | 58% |
| 4.0 s after sending | 1950 | 102,299 | 2% | 3% |

Middle values: round trip 111 ms, order sent 20.9 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1665 windows, from a later HTTP look in 285.

Windows: cancelled 135, kept 1815, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1540 | 27 | 1511 (0) | $780.19 | $+411.79 | +52.8% | +5% to +105% |
| Main with 5 shares | 1540 | 27 | 1511 (0) | $78.25 | $+56.75 | +72.5% | +30% to +112% |
| Every window, real place in the queue | 1658 | 29 | 1623 (0) | $838.19 | $+453.79 | +54.1% | +5% to +108% |
| Every window, always first (ideal, not reachable) | 1658 | 30 | 1626 (0) | $840.31 | $+463.27 | +55.1% | +6% to +109% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
