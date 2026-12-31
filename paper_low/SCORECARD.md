# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 10:07 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1839 | 0 | 93% | 98% |
| 0.0 s after sending | 1839 | 0 | 96% | 99% |
| 0.1 s after sending | 1839 | 0 | 93% | 98% |
| 0.25 s after sending | 1839 | 0 | 93% | 98% |
| 0.5 s after sending | 1839 | 0 | 92% | 98% |
| 1.0 s after sending | 1839 | 0 | 87% | 96% |
| 2.0 s after sending | 1839 | 84 | 50% | 57% |
| 4.0 s after sending | 1839 | 102,389 | 2% | 3% |

Middle values: round trip 110 ms, order sent 20.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1567 windows, from a later HTTP look in 272.

Windows: cancelled 128, kept 1711.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1435 | 26 | 1407 (0) | $727.56 | $+451.40 | +62.0% | +21% to +107% |
| Main with 5 shares | 1435 | 26 | 1407 (0) | $72.95 | $+57.05 | +78.2% | +39% to +118% |
| Every window, real place in the queue | 1546 | 28 | 1512 (0) | $782.06 | $+496.90 | +63.5% | +23% to +113% |
| Every window, always first (ideal, not reachable) | 1546 | 29 | 1515 (0) | $784.18 | $+506.38 | +64.6% | +24% to +114% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
