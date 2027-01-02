# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 03:02 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2328 | 0 | 92% | 98% |
| 0.0 s after sending | 2328 | 0 | 96% | 99% |
| 0.1 s after sending | 2328 | 0 | 92% | 98% |
| 0.25 s after sending | 2328 | 0 | 92% | 98% |
| 0.5 s after sending | 2328 | 0 | 90% | 98% |
| 1.0 s after sending | 2328 | 0 | 85% | 95% |
| 2.0 s after sending | 2328 | 102 | 50% | 57% |
| 4.0 s after sending | 2328 | 101,965 | 2% | 2% |

Middle values: round trip 114 ms, order sent 23.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1970 windows, from a later HTTP look in 358.

Windows: cancelled 191, kept 2137, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1893 | 32 | 1853 (0) | $955.91 | $+458.29 | +47.9% | +3% to +94% |
| Main with 5 shares | 1893 | 32 | 1853 (0) | $95.85 | $+64.15 | +66.9% | +25% to +106% |
| Every window, real place in the queue | 2036 | 34 | 1990 (0) | $1026.41 | $+487.79 | +47.5% | +2% to +97% |
| Every window, always first (ideal, not reachable) | 2036 | 36 | 1992 (0) | $1029.03 | $+546.77 | +53.1% | +6% to +102% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
