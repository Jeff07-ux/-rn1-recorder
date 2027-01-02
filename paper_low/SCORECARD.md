# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 09:16 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2403 | 0 | 92% | 98% |
| 0.0 s after sending | 2403 | 0 | 96% | 99% |
| 0.1 s after sending | 2403 | 0 | 92% | 98% |
| 0.25 s after sending | 2403 | 0 | 92% | 98% |
| 0.5 s after sending | 2403 | 0 | 90% | 98% |
| 1.0 s after sending | 2403 | 0 | 85% | 95% |
| 2.0 s after sending | 2403 | 78 | 50% | 57% |
| 4.0 s after sending | 2403 | 101,916 | 2% | 2% |

Middle values: round trip 113 ms, order sent 24.3 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 2030 windows, from a later HTTP look in 373.

Windows: cancelled 196, kept 2207, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1945 | 33 | 1903 (0) | $981.91 | $+482.29 | +49.1% | +6% to +94% |
| Main with 5 shares | 1945 | 33 | 1903 (0) | $98.45 | $+66.55 | +67.6% | +27% to +105% |
| Every window, real place in the queue | 2109 | 35 | 2061 (0) | $1062.91 | $+501.29 | +47.2% | +4% to +96% |
| Every window, always first (ideal, not reachable) | 2109 | 37 | 2063 (0) | $1065.53 | $+560.27 | +52.6% | +7% to +99% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
