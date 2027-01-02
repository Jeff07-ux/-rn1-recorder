# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 06:27 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2369 | 0 | 92% | 98% |
| 0.0 s after sending | 2369 | 0 | 96% | 99% |
| 0.1 s after sending | 2369 | 0 | 92% | 98% |
| 0.25 s after sending | 2369 | 0 | 92% | 98% |
| 0.5 s after sending | 2369 | 0 | 90% | 98% |
| 1.0 s after sending | 2369 | 0 | 85% | 95% |
| 2.0 s after sending | 2369 | 96 | 50% | 57% |
| 4.0 s after sending | 2369 | 101,936 | 2% | 2% |

Middle values: round trip 114 ms, order sent 23.8 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 2000 windows, from a later HTTP look in 369.

Windows: cancelled 194, kept 2175, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1924 | 33 | 1882 (0) | $971.41 | $+492.79 | +50.7% | +8% to +96% |
| Main with 5 shares | 1924 | 33 | 1882 (0) | $97.40 | $+67.60 | +69.4% | +29% to +108% |
| Every window, real place in the queue | 2076 | 35 | 2028 (0) | $1046.41 | $+517.79 | +49.5% | +7% to +98% |
| Every window, always first (ideal, not reachable) | 2076 | 37 | 2030 (0) | $1049.03 | $+576.77 | +55.0% | +10% to +103% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
