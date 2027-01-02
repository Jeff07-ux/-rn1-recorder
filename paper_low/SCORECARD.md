# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 05:26 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2357 | 0 | 92% | 98% |
| 0.0 s after sending | 2357 | 0 | 96% | 99% |
| 0.1 s after sending | 2357 | 0 | 92% | 98% |
| 0.25 s after sending | 2357 | 0 | 92% | 98% |
| 0.5 s after sending | 2357 | 0 | 90% | 98% |
| 1.0 s after sending | 2357 | 0 | 85% | 95% |
| 2.0 s after sending | 2357 | 100 | 50% | 57% |
| 4.0 s after sending | 2357 | 101,941 | 2% | 2% |

Middle values: round trip 114 ms, order sent 23.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1992 windows, from a later HTTP look in 365.

Windows: cancelled 194, kept 2163, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1914 | 33 | 1872 (0) | $966.41 | $+497.79 | +51.5% | +9% to +98% |
| Main with 5 shares | 1914 | 33 | 1872 (0) | $96.90 | $+68.10 | +70.3% | +30% to +109% |
| Every window, real place in the queue | 2064 | 35 | 2016 (0) | $1040.41 | $+523.79 | +50.3% | +7% to +99% |
| Every window, always first (ideal, not reachable) | 2064 | 37 | 2018 (0) | $1043.03 | $+582.77 | +55.9% | +11% to +104% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
