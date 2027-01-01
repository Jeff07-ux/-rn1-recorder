# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 10:17 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2127 | 0 | 92% | 98% |
| 0.0 s after sending | 2127 | 0 | 96% | 99% |
| 0.1 s after sending | 2127 | 0 | 92% | 98% |
| 0.25 s after sending | 2127 | 0 | 92% | 98% |
| 0.5 s after sending | 2127 | 0 | 91% | 98% |
| 1.0 s after sending | 2127 | 0 | 85% | 95% |
| 2.0 s after sending | 2127 | 90 | 50% | 57% |
| 4.0 s after sending | 2127 | 102,131 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.0 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1802 windows, from a later HTTP look in 325.

Windows: cancelled 166, kept 1961, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1708 | 27 | 1673 (0) | $861.19 | $+330.79 | +38.4% | -15% to +91% |
| Main with 5 shares | 1708 | 27 | 1673 (0) | $86.35 | $+48.65 | +56.3% | +5% to +104% |
| Every window, real place in the queue | 1836 | 29 | 1795 (0) | $924.19 | $+367.79 | +39.8% | -15% to +95% |
| Every window, always first (ideal, not reachable) | 1836 | 30 | 1798 (0) | $926.31 | $+377.27 | +40.7% | -14% to +96% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
