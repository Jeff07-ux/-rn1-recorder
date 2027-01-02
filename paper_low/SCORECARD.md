# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 04:56 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2351 | 0 | 92% | 98% |
| 0.0 s after sending | 2351 | 0 | 96% | 99% |
| 0.1 s after sending | 2351 | 0 | 92% | 98% |
| 0.25 s after sending | 2351 | 0 | 92% | 98% |
| 0.5 s after sending | 2351 | 0 | 90% | 98% |
| 1.0 s after sending | 2351 | 0 | 85% | 95% |
| 2.0 s after sending | 2351 | 100 | 50% | 57% |
| 4.0 s after sending | 2351 | 101,949 | 2% | 2% |

Middle values: round trip 114 ms, order sent 23.5 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1988 windows, from a later HTTP look in 363.

Windows: cancelled 193, kept 2158, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1910 | 33 | 1868 (0) | $964.41 | $+499.79 | +51.8% | +9% to +98% |
| Main with 5 shares | 1910 | 33 | 1868 (0) | $96.70 | $+68.30 | +70.6% | +30% to +110% |
| Every window, real place in the queue | 2058 | 35 | 2010 (0) | $1037.41 | $+526.79 | +50.8% | +8% to +99% |
| Every window, always first (ideal, not reachable) | 2058 | 37 | 2012 (0) | $1040.03 | $+585.77 | +56.3% | +11% to +105% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
