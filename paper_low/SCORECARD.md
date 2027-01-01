# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 11:36 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2143 | 0 | 92% | 98% |
| 0.0 s after sending | 2143 | 0 | 96% | 99% |
| 0.1 s after sending | 2143 | 0 | 92% | 98% |
| 0.25 s after sending | 2143 | 0 | 92% | 98% |
| 0.5 s after sending | 2143 | 0 | 90% | 98% |
| 1.0 s after sending | 2143 | 0 | 85% | 95% |
| 2.0 s after sending | 2143 | 100 | 50% | 57% |
| 4.0 s after sending | 2143 | 102,124 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1814 windows, from a later HTTP look in 329.

Windows: cancelled 170, kept 1973, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1724 | 27 | 1689 (0) | $869.19 | $+322.79 | +37.1% | -17% to +90% |
| Main with 5 shares | 1724 | 27 | 1689 (0) | $87.15 | $+47.85 | +54.9% | +3% to +104% |
| Every window, real place in the queue | 1852 | 29 | 1811 (0) | $932.19 | $+359.79 | +38.6% | -17% to +94% |
| Every window, always first (ideal, not reachable) | 1852 | 30 | 1814 (0) | $934.31 | $+369.27 | +39.5% | -15% to +94% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
