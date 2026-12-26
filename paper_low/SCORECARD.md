# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 14:27 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 451 | 0 | 94% | 98% |
| 0.0 s after sending | 451 | 0 | 96% | 98% |
| 0.1 s after sending | 451 | 0 | 94% | 98% |
| 0.25 s after sending | 451 | 0 | 94% | 98% |
| 0.5 s after sending | 451 | 0 | 92% | 98% |
| 1.0 s after sending | 451 | 0 | 86% | 95% |
| 2.0 s after sending | 451 | 950 | 45% | 50% |
| 4.0 s after sending | 451 | 102,149 | 2% | 2% |

Middle values: round trip 108 ms, order sent 19.0 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 395 windows, from a later HTTP look in 56.

Windows: cancelled 26, kept 425.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 148 | 3 | 144 (0) | $74.60 | $+35.42 | +47.5% | after 5 days |
| Main with 5 shares | 148 | 3 | 144 (0) | $7.50 | $+7.50 | +100.0% | after 5 days |
| Every window, real place in the queue | 158 | 3 | 152 (0) | $78.60 | $+31.42 | +40.0% | after 5 days |
| Every window, always first (ideal, not reachable) | 158 | 3 | 154 (0) | $79.60 | $+30.42 | +38.2% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
