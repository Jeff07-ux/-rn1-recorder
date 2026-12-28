# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 28 Dec 2026 22:31 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 3.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1124 | 0 | 92% | 97% |
| 0.0 s after sending | 1124 | 0 | 95% | 98% |
| 0.1 s after sending | 1124 | 0 | 92% | 97% |
| 0.25 s after sending | 1124 | 0 | 92% | 97% |
| 0.5 s after sending | 1124 | 0 | 90% | 97% |
| 1.0 s after sending | 1124 | 0 | 85% | 94% |
| 2.0 s after sending | 1124 | 962 | 44% | 51% |
| 4.0 s after sending | 1124 | 102,219 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 933 windows, from a later HTTP look in 191.

Windows: cancelled 93, kept 1031.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 757 | 15 | 740 (0) | $384.30 | $+325.72 | +84.8% | after 5 days |
| Main with 5 shares | 757 | 15 | 740 (0) | $38.50 | $+36.50 | +94.8% | after 5 days |
| Every window, real place in the queue | 831 | 17 | 808 (0) | $420.30 | $+389.72 | +92.7% | after 5 days |
| Every window, always first (ideal, not reachable) | 831 | 18 | 811 (0) | $422.42 | $+399.20 | +94.5% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
