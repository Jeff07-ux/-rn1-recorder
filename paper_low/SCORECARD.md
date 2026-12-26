# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 21:46 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 539 | 0 | 93% | 97% |
| 0.0 s after sending | 539 | 0 | 96% | 98% |
| 0.1 s after sending | 539 | 0 | 93% | 97% |
| 0.25 s after sending | 539 | 0 | 93% | 97% |
| 0.5 s after sending | 539 | 0 | 91% | 97% |
| 1.0 s after sending | 539 | 0 | 85% | 95% |
| 2.0 s after sending | 539 | 957 | 45% | 51% |
| 4.0 s after sending | 539 | 102,224 | 1% | 1% |

Middle values: round trip 110 ms, order sent 19.1 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 469 windows, from a later HTTP look in 70.

Windows: cancelled 38, kept 501.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 230 | 5 | 224 (0) | $116.60 | $+93.42 | +80.1% | after 5 days |
| Main with 5 shares | 230 | 5 | 224 (0) | $11.70 | $+13.30 | +113.7% | after 5 days |
| Every window, real place in the queue | 246 | 5 | 238 (0) | $123.60 | $+86.42 | +69.9% | after 5 days |
| Every window, always first (ideal, not reachable) | 246 | 5 | 240 (0) | $124.60 | $+85.42 | +68.6% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
