# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 02:36 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 309 | 0 | 94% | 97% |
| 0.0 s after sending | 309 | 0 | 96% | 98% |
| 0.1 s after sending | 309 | 0 | 94% | 97% |
| 0.25 s after sending | 309 | 0 | 94% | 97% |
| 0.5 s after sending | 309 | 0 | 93% | 97% |
| 1.0 s after sending | 309 | 0 | 87% | 95% |
| 2.0 s after sending | 309 | 872 | 46% | 51% |
| 4.0 s after sending | 309 | 102,122 | 2% | 2% |

Middle values: round trip 102 ms, order sent 19.1 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 272 windows, from a later HTTP look in 37.

Windows: cancelled 18, kept 291.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 15 | 1 | 14 (0) | $8.00 | $+42.00 | +525.0% | after 5 days |
| Main with 5 shares | 15 | 1 | 14 (0) | $0.80 | $+4.20 | +525.0% | after 5 days |
| Every window, real place in the queue | 16 | 1 | 15 (0) | $8.50 | $+41.50 | +488.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 16 | 1 | 15 (0) | $8.50 | $+41.50 | +488.2% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
