# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 23:02 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2280 | 0 | 92% | 98% |
| 0.0 s after sending | 2280 | 0 | 96% | 99% |
| 0.1 s after sending | 2280 | 0 | 92% | 98% |
| 0.25 s after sending | 2280 | 0 | 92% | 98% |
| 0.5 s after sending | 2280 | 0 | 90% | 98% |
| 1.0 s after sending | 2280 | 0 | 85% | 95% |
| 2.0 s after sending | 2280 | 168 | 50% | 57% |
| 4.0 s after sending | 2280 | 101,997 | 2% | 2% |

Middle values: round trip 115 ms, order sent 22.8 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1928 windows, from a later HTTP look in 352.

Windows: cancelled 189, kept 2091, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1850 | 32 | 1810 (0) | $934.41 | $+479.79 | +51.3% | +7% to +98% |
| Main with 5 shares | 1850 | 32 | 1810 (0) | $93.70 | $+66.30 | +70.8% | +28% to +110% |
| Every window, real place in the queue | 1988 | 34 | 1942 (0) | $1002.41 | $+511.79 | +51.1% | +6% to +101% |
| Every window, always first (ideal, not reachable) | 1988 | 35 | 1945 (0) | $1004.53 | $+521.27 | +51.9% | +8% to +102% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
