# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 07:57 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2387 | 0 | 92% | 98% |
| 0.0 s after sending | 2387 | 0 | 96% | 99% |
| 0.1 s after sending | 2387 | 0 | 92% | 98% |
| 0.25 s after sending | 2387 | 0 | 92% | 98% |
| 0.5 s after sending | 2387 | 0 | 90% | 98% |
| 1.0 s after sending | 2387 | 0 | 85% | 94% |
| 2.0 s after sending | 2387 | 100 | 50% | 57% |
| 4.0 s after sending | 2387 | 101,923 | 2% | 2% |

Middle values: round trip 113 ms, order sent 24.1 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 2016 windows, from a later HTTP look in 371.

Windows: cancelled 195, kept 2192, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1935 | 33 | 1893 (0) | $976.91 | $+487.29 | +49.9% | +7% to +95% |
| Main with 5 shares | 1935 | 33 | 1893 (0) | $97.95 | $+67.05 | +68.5% | +28% to +106% |
| Every window, real place in the queue | 2094 | 35 | 2046 (0) | $1055.41 | $+508.79 | +48.2% | +5% to +97% |
| Every window, always first (ideal, not reachable) | 2094 | 37 | 2048 (0) | $1058.03 | $+567.77 | +53.7% | +9% to +101% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
