# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 22:08 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2269 | 0 | 92% | 98% |
| 0.0 s after sending | 2269 | 0 | 96% | 99% |
| 0.1 s after sending | 2269 | 0 | 92% | 98% |
| 0.25 s after sending | 2269 | 0 | 92% | 98% |
| 0.5 s after sending | 2269 | 0 | 90% | 98% |
| 1.0 s after sending | 2269 | 0 | 85% | 95% |
| 2.0 s after sending | 2269 | 168 | 50% | 57% |
| 4.0 s after sending | 2269 | 102,009 | 2% | 2% |

Middle values: round trip 115 ms, order sent 22.8 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1919 windows, from a later HTTP look in 350.

Windows: cancelled 189, kept 2080, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1839 | 31 | 1800 (0) | $928.41 | $+435.79 | +46.9% | +3% to +94% |
| Main with 5 shares | 1839 | 31 | 1800 (0) | $93.10 | $+61.90 | +66.5% | +25% to +106% |
| Every window, real place in the queue | 1977 | 33 | 1932 (0) | $996.41 | $+467.79 | +46.9% | +3% to +98% |
| Every window, always first (ideal, not reachable) | 1977 | 34 | 1935 (0) | $998.53 | $+477.27 | +47.8% | +4% to +98% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
