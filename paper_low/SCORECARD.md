# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 17:21 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 486 | 0 | 94% | 98% |
| 0.0 s after sending | 486 | 0 | 97% | 98% |
| 0.1 s after sending | 486 | 0 | 94% | 98% |
| 0.25 s after sending | 486 | 0 | 94% | 98% |
| 0.5 s after sending | 486 | 0 | 92% | 98% |
| 1.0 s after sending | 486 | 0 | 86% | 95% |
| 2.0 s after sending | 486 | 953 | 45% | 51% |
| 4.0 s after sending | 486 | 102,185 | 2% | 2% |

Middle values: round trip 109 ms, order sent 19.0 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 425 windows, from a later HTTP look in 61.

Windows: cancelled 30, kept 456.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 180 | 5 | 174 (0) | $91.60 | $+118.42 | +129.3% | after 5 days |
| Main with 5 shares | 180 | 5 | 174 (0) | $9.20 | $+15.80 | +171.7% | after 5 days |
| Every window, real place in the queue | 193 | 5 | 185 (0) | $97.10 | $+112.92 | +116.3% | after 5 days |
| Every window, always first (ideal, not reachable) | 193 | 5 | 187 (0) | $98.10 | $+111.92 | +114.1% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
