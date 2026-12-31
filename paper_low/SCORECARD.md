# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 19:57 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1956 | 0 | 93% | 98% |
| 0.0 s after sending | 1956 | 0 | 97% | 99% |
| 0.1 s after sending | 1956 | 0 | 93% | 98% |
| 0.25 s after sending | 1956 | 0 | 93% | 98% |
| 0.5 s after sending | 1956 | 0 | 92% | 98% |
| 1.0 s after sending | 1956 | 0 | 87% | 96% |
| 2.0 s after sending | 1956 | 0 | 51% | 58% |
| 4.0 s after sending | 1956 | 102,294 | 2% | 3% |

Middle values: round trip 111 ms, order sent 20.9 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1670 windows, from a later HTTP look in 286.

Windows: cancelled 136, kept 1820, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1545 | 27 | 1516 (0) | $782.69 | $+409.29 | +52.3% | +4% to +104% |
| Main with 5 shares | 1545 | 27 | 1516 (0) | $78.50 | $+56.50 | +72.0% | +29% to +112% |
| Every window, real place in the queue | 1664 | 29 | 1629 (0) | $841.19 | $+450.79 | +53.6% | +4% to +107% |
| Every window, always first (ideal, not reachable) | 1664 | 30 | 1632 (0) | $843.31 | $+460.27 | +54.6% | +5% to +109% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
