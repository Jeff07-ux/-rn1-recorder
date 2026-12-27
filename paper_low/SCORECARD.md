# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 11:06 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 699 | 0 | 92% | 97% |
| 0.0 s after sending | 699 | 0 | 96% | 98% |
| 0.1 s after sending | 699 | 0 | 92% | 97% |
| 0.25 s after sending | 699 | 0 | 92% | 97% |
| 0.5 s after sending | 699 | 0 | 90% | 97% |
| 1.0 s after sending | 699 | 0 | 85% | 94% |
| 2.0 s after sending | 699 | 1,044 | 43% | 50% |
| 4.0 s after sending | 699 | 102,221 | 2% | 2% |

Middle values: round trip 113 ms, order sent 19.5 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 591 windows, from a later HTTP look in 108.

Windows: cancelled 56, kept 643.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 383 | 8 | 374 (0) | $194.30 | $+165.72 | +85.3% | after 5 days |
| Main with 5 shares | 383 | 8 | 374 (0) | $19.50 | $+20.50 | +105.1% | after 5 days |
| Every window, real place in the queue | 406 | 8 | 394 (0) | $204.30 | $+155.72 | +76.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 406 | 8 | 397 (0) | $205.80 | $+154.22 | +74.9% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
