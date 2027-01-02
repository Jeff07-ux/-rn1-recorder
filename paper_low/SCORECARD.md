# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 08:27 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2393 | 0 | 92% | 98% |
| 0.0 s after sending | 2393 | 0 | 96% | 99% |
| 0.1 s after sending | 2393 | 0 | 92% | 98% |
| 0.25 s after sending | 2393 | 0 | 92% | 98% |
| 0.5 s after sending | 2393 | 0 | 90% | 98% |
| 1.0 s after sending | 2393 | 0 | 85% | 94% |
| 2.0 s after sending | 2393 | 90 | 50% | 57% |
| 4.0 s after sending | 2393 | 101,920 | 2% | 3% |

Middle values: round trip 113 ms, order sent 24.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 2021 windows, from a later HTTP look in 372.

Windows: cancelled 195, kept 2198, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1938 | 33 | 1896 (0) | $978.41 | $+485.79 | +49.7% | +7% to +95% |
| Main with 5 shares | 1938 | 33 | 1896 (0) | $98.10 | $+66.90 | +68.2% | +27% to +106% |
| Every window, real place in the queue | 2100 | 35 | 2052 (0) | $1058.41 | $+505.79 | +47.8% | +4% to +97% |
| Every window, always first (ideal, not reachable) | 2100 | 37 | 2054 (0) | $1061.03 | $+564.77 | +53.2% | +8% to +100% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
