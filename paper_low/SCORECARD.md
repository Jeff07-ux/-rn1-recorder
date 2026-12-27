# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 08:36 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 669 | 0 | 92% | 97% |
| 0.0 s after sending | 669 | 0 | 96% | 98% |
| 0.1 s after sending | 669 | 0 | 92% | 97% |
| 0.25 s after sending | 669 | 0 | 92% | 97% |
| 0.5 s after sending | 669 | 0 | 90% | 97% |
| 1.0 s after sending | 669 | 0 | 85% | 95% |
| 2.0 s after sending | 669 | 1,057 | 43% | 49% |
| 4.0 s after sending | 669 | 102,221 | 2% | 2% |

Middle values: round trip 112 ms, order sent 19.4 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 572 windows, from a later HTTP look in 97.

Windows: cancelled 54, kept 615.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 355 | 7 | 347 (0) | $179.80 | $+130.22 | +72.4% | after 5 days |
| Main with 5 shares | 355 | 7 | 347 (0) | $18.05 | $+16.95 | +93.9% | after 5 days |
| Every window, real place in the queue | 376 | 7 | 365 (0) | $188.80 | $+121.22 | +64.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 376 | 7 | 368 (0) | $190.30 | $+119.72 | +62.9% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
