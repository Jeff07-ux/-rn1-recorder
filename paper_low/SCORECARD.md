# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 11:17 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2139 | 0 | 92% | 98% |
| 0.0 s after sending | 2139 | 0 | 96% | 99% |
| 0.1 s after sending | 2139 | 0 | 92% | 98% |
| 0.25 s after sending | 2139 | 0 | 92% | 98% |
| 0.5 s after sending | 2139 | 0 | 91% | 98% |
| 1.0 s after sending | 2139 | 0 | 85% | 95% |
| 2.0 s after sending | 2139 | 100 | 50% | 57% |
| 4.0 s after sending | 2139 | 102,125 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1812 windows, from a later HTTP look in 327.

Windows: cancelled 168, kept 1971, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1720 | 27 | 1685 (0) | $867.19 | $+324.79 | +37.5% | -17% to +90% |
| Main with 5 shares | 1720 | 27 | 1685 (0) | $86.95 | $+48.05 | +55.3% | +4% to +104% |
| Every window, real place in the queue | 1848 | 29 | 1807 (0) | $930.19 | $+361.79 | +38.9% | -16% to +94% |
| Every window, always first (ideal, not reachable) | 1848 | 30 | 1810 (0) | $932.31 | $+371.27 | +39.8% | -15% to +94% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
