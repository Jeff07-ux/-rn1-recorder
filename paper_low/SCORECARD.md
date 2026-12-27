# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 00:46 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 575 | 0 | 93% | 97% |
| 0.0 s after sending | 575 | 0 | 96% | 98% |
| 0.1 s after sending | 575 | 0 | 93% | 97% |
| 0.25 s after sending | 575 | 0 | 93% | 97% |
| 0.5 s after sending | 575 | 0 | 90% | 97% |
| 1.0 s after sending | 575 | 0 | 85% | 95% |
| 2.0 s after sending | 575 | 1,044 | 43% | 50% |
| 4.0 s after sending | 575 | 102,239 | 1% | 1% |

Middle values: round trip 110 ms, order sent 19.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 501 windows, from a later HTTP look in 74.

Windows: cancelled 43, kept 532.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 265 | 5 | 259 (0) | $134.10 | $+75.92 | +56.6% | after 5 days |
| Main with 5 shares | 265 | 5 | 259 (0) | $13.45 | $+11.55 | +85.9% | after 5 days |
| Every window, real place in the queue | 282 | 5 | 274 (0) | $141.60 | $+68.42 | +48.3% | after 5 days |
| Every window, always first (ideal, not reachable) | 282 | 5 | 276 (0) | $142.60 | $+67.42 | +47.3% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
