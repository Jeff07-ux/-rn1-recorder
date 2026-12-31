# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 18:33 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1939 | 0 | 93% | 98% |
| 0.0 s after sending | 1939 | 0 | 96% | 99% |
| 0.1 s after sending | 1939 | 0 | 93% | 98% |
| 0.25 s after sending | 1939 | 0 | 93% | 98% |
| 0.5 s after sending | 1939 | 0 | 92% | 98% |
| 1.0 s after sending | 1939 | 0 | 87% | 96% |
| 2.0 s after sending | 1939 | 0 | 51% | 58% |
| 4.0 s after sending | 1939 | 102,312 | 2% | 3% |

Middle values: round trip 111 ms, order sent 20.9 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1658 windows, from a later HTTP look in 281.

Windows: cancelled 134, kept 1805, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1530 | 27 | 1501 (0) | $775.19 | $+416.79 | +53.8% | +8% to +105% |
| Main with 5 shares | 1530 | 27 | 1501 (0) | $77.75 | $+57.25 | +73.6% | +33% to +112% |
| Every window, real place in the queue | 1647 | 29 | 1612 (0) | $832.69 | $+459.29 | +55.2% | +8% to +109% |
| Every window, always first (ideal, not reachable) | 1647 | 30 | 1615 (0) | $834.81 | $+468.77 | +56.2% | +9% to +109% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
