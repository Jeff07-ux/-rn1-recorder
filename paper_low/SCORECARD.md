# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 15:21 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 462 | 0 | 94% | 98% |
| 0.0 s after sending | 462 | 0 | 97% | 98% |
| 0.1 s after sending | 462 | 0 | 94% | 98% |
| 0.25 s after sending | 462 | 0 | 94% | 98% |
| 0.5 s after sending | 462 | 0 | 92% | 98% |
| 1.0 s after sending | 462 | 0 | 86% | 95% |
| 2.0 s after sending | 462 | 953 | 45% | 50% |
| 4.0 s after sending | 462 | 102,162 | 2% | 2% |

Middle values: round trip 108 ms, order sent 19.0 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 405 windows, from a later HTTP look in 57.

Windows: cancelled 27, kept 435.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 158 | 3 | 154 (0) | $79.60 | $+30.42 | +38.2% | after 5 days |
| Main with 5 shares | 158 | 3 | 154 (0) | $8.00 | $+7.00 | +87.5% | after 5 days |
| Every window, real place in the queue | 169 | 3 | 163 (0) | $84.10 | $+25.92 | +30.8% | after 5 days |
| Every window, always first (ideal, not reachable) | 169 | 3 | 165 (0) | $85.10 | $+24.92 | +29.3% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
