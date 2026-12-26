# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 03:06 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 315 | 0 | 94% | 97% |
| 0.0 s after sending | 315 | 0 | 97% | 98% |
| 0.1 s after sending | 315 | 0 | 94% | 97% |
| 0.25 s after sending | 315 | 0 | 94% | 97% |
| 0.5 s after sending | 315 | 0 | 93% | 97% |
| 1.0 s after sending | 315 | 0 | 87% | 95% |
| 2.0 s after sending | 315 | 864 | 46% | 51% |
| 4.0 s after sending | 315 | 102,125 | 2% | 2% |

Middle values: round trip 102 ms, order sent 19.1 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 277 windows, from a later HTTP look in 38.

Windows: cancelled 18, kept 297.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 20 | 1 | 19 (0) | $10.50 | $+39.50 | +376.2% | after 5 days |
| Main with 5 shares | 20 | 1 | 19 (0) | $1.05 | $+3.95 | +376.2% | after 5 days |
| Every window, real place in the queue | 22 | 1 | 21 (0) | $11.50 | $+38.50 | +334.8% | after 5 days |
| Every window, always first (ideal, not reachable) | 22 | 1 | 21 (0) | $11.50 | $+38.50 | +334.8% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
