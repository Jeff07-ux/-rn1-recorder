# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 19:37 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2239 | 0 | 92% | 98% |
| 0.0 s after sending | 2239 | 0 | 96% | 99% |
| 0.1 s after sending | 2239 | 0 | 92% | 98% |
| 0.25 s after sending | 2239 | 0 | 92% | 98% |
| 0.5 s after sending | 2239 | 0 | 90% | 98% |
| 1.0 s after sending | 2239 | 0 | 85% | 95% |
| 2.0 s after sending | 2239 | 144 | 50% | 57% |
| 4.0 s after sending | 2239 | 102,040 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.6 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1894 windows, from a later HTTP look in 345.

Windows: cancelled 184, kept 2055, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1812 | 27 | 1777 (0) | $913.19 | $+278.79 | +30.5% | -26% to +87% |
| Main with 5 shares | 1812 | 27 | 1777 (0) | $91.55 | $+43.45 | +47.5% | -10% to +101% |
| Every window, real place in the queue | 1947 | 29 | 1906 (0) | $979.69 | $+312.29 | +31.9% | -25% to +90% |
| Every window, always first (ideal, not reachable) | 1947 | 30 | 1909 (0) | $981.81 | $+321.77 | +32.8% | -24% to +90% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
