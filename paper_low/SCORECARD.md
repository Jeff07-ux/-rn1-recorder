# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 03:51 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2338 | 0 | 92% | 98% |
| 0.0 s after sending | 2338 | 0 | 96% | 99% |
| 0.1 s after sending | 2338 | 0 | 92% | 98% |
| 0.25 s after sending | 2338 | 0 | 92% | 98% |
| 0.5 s after sending | 2338 | 0 | 90% | 98% |
| 1.0 s after sending | 2338 | 0 | 85% | 94% |
| 2.0 s after sending | 2338 | 125 | 50% | 57% |
| 4.0 s after sending | 2338 | 101,957 | 2% | 2% |

Middle values: round trip 114 ms, order sent 23.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1978 windows, from a later HTTP look in 360.

Windows: cancelled 192, kept 2146, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1901 | 33 | 1860 (0) | $960.41 | $+503.79 | +52.5% | +10% to +99% |
| Main with 5 shares | 1901 | 33 | 1860 (0) | $96.30 | $+68.70 | +71.3% | +31% to +112% |
| Every window, real place in the queue | 2045 | 35 | 1998 (0) | $1031.41 | $+532.79 | +51.7% | +8% to +101% |
| Every window, always first (ideal, not reachable) | 2045 | 37 | 2000 (0) | $1034.03 | $+591.77 | +57.2% | +13% to +106% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
