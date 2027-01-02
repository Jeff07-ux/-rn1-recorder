# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 04:26 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2345 | 0 | 92% | 98% |
| 0.0 s after sending | 2345 | 0 | 96% | 99% |
| 0.1 s after sending | 2345 | 0 | 92% | 98% |
| 0.25 s after sending | 2345 | 0 | 92% | 98% |
| 0.5 s after sending | 2345 | 0 | 90% | 98% |
| 1.0 s after sending | 2345 | 0 | 85% | 94% |
| 2.0 s after sending | 2345 | 101 | 50% | 57% |
| 4.0 s after sending | 2345 | 101,954 | 2% | 2% |

Middle values: round trip 114 ms, order sent 23.4 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1983 windows, from a later HTTP look in 362.

Windows: cancelled 192, kept 2153, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1907 | 33 | 1866 (0) | $963.41 | $+500.79 | +52.0% | +9% to +99% |
| Main with 5 shares | 1907 | 33 | 1866 (0) | $96.60 | $+68.40 | +70.8% | +30% to +110% |
| Every window, real place in the queue | 2053 | 35 | 2006 (0) | $1035.41 | $+528.79 | +51.1% | +8% to +99% |
| Every window, always first (ideal, not reachable) | 2053 | 37 | 2008 (0) | $1038.03 | $+587.77 | +56.6% | +12% to +106% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
