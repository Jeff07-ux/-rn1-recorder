# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 21:16 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 533 | 0 | 93% | 97% |
| 0.0 s after sending | 533 | 0 | 96% | 98% |
| 0.1 s after sending | 533 | 0 | 93% | 97% |
| 0.25 s after sending | 533 | 0 | 93% | 97% |
| 0.5 s after sending | 533 | 0 | 91% | 97% |
| 1.0 s after sending | 533 | 0 | 86% | 95% |
| 2.0 s after sending | 533 | 958 | 44% | 50% |
| 4.0 s after sending | 533 | 102,219 | 2% | 2% |

Middle values: round trip 109 ms, order sent 19.1 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 464 windows, from a later HTTP look in 69.

Windows: cancelled 37, kept 496.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 225 | 5 | 219 (0) | $114.10 | $+95.92 | +84.1% | after 5 days |
| Main with 5 shares | 225 | 5 | 219 (0) | $11.45 | $+13.55 | +118.3% | after 5 days |
| Every window, real place in the queue | 240 | 5 | 232 (0) | $120.60 | $+89.42 | +74.1% | after 5 days |
| Every window, always first (ideal, not reachable) | 240 | 5 | 234 (0) | $121.60 | $+88.42 | +72.7% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
