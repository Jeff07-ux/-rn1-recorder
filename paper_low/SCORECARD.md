# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 00:32 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2298 | 0 | 92% | 98% |
| 0.0 s after sending | 2298 | 0 | 96% | 99% |
| 0.1 s after sending | 2298 | 0 | 92% | 98% |
| 0.25 s after sending | 2298 | 0 | 92% | 98% |
| 0.5 s after sending | 2298 | 0 | 90% | 98% |
| 1.0 s after sending | 2298 | 0 | 85% | 95% |
| 2.0 s after sending | 2298 | 104 | 50% | 57% |
| 4.0 s after sending | 2298 | 101,987 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.9 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1943 windows, from a later HTTP look in 355.

Windows: cancelled 189, kept 2109, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1867 | 32 | 1827 (0) | $942.91 | $+471.29 | +50.0% | +5% to +97% |
| Main with 5 shares | 1867 | 32 | 1827 (0) | $94.55 | $+65.45 | +69.2% | +27% to +109% |
| Every window, real place in the queue | 2006 | 34 | 1960 (0) | $1011.41 | $+502.79 | +49.7% | +4% to +99% |
| Every window, always first (ideal, not reachable) | 2006 | 36 | 1962 (0) | $1014.03 | $+561.77 | +55.4% | +9% to +106% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
