# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 10:47 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2133 | 0 | 92% | 98% |
| 0.0 s after sending | 2133 | 0 | 96% | 99% |
| 0.1 s after sending | 2133 | 0 | 92% | 98% |
| 0.25 s after sending | 2133 | 0 | 92% | 98% |
| 0.5 s after sending | 2133 | 0 | 91% | 98% |
| 1.0 s after sending | 2133 | 0 | 85% | 95% |
| 2.0 s after sending | 2133 | 96 | 50% | 57% |
| 4.0 s after sending | 2133 | 102,127 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.1 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1808 windows, from a later HTTP look in 325.

Windows: cancelled 167, kept 1966, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1714 | 27 | 1679 (0) | $864.19 | $+327.79 | +37.9% | -16% to +90% |
| Main with 5 shares | 1714 | 27 | 1679 (0) | $86.65 | $+48.35 | +55.8% | +4% to +104% |
| Every window, real place in the queue | 1842 | 29 | 1801 (0) | $927.19 | $+364.79 | +39.3% | -15% to +95% |
| Every window, always first (ideal, not reachable) | 1842 | 30 | 1804 (0) | $929.31 | $+374.27 | +40.3% | -14% to +95% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
