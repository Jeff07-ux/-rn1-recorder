# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 04:11 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 616 | 0 | 93% | 97% |
| 0.0 s after sending | 616 | 0 | 96% | 98% |
| 0.1 s after sending | 616 | 0 | 93% | 97% |
| 0.25 s after sending | 616 | 0 | 93% | 97% |
| 0.5 s after sending | 616 | 0 | 91% | 97% |
| 1.0 s after sending | 616 | 0 | 85% | 95% |
| 2.0 s after sending | 616 | 981 | 44% | 50% |
| 4.0 s after sending | 616 | 102,246 | 1% | 1% |

Middle values: round trip 111 ms, order sent 19.3 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 534 windows, from a later HTTP look in 82.

Windows: cancelled 46, kept 570.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 305 | 6 | 298 (0) | $154.30 | $+105.72 | +68.5% | after 5 days |
| Main with 5 shares | 305 | 6 | 298 (0) | $15.50 | $+14.50 | +93.5% | after 5 days |
| Every window, real place in the queue | 323 | 6 | 314 (0) | $162.30 | $+97.72 | +60.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 323 | 6 | 316 (0) | $163.30 | $+96.72 | +59.2% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
