# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 00:46 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2014 | 0 | 93% | 98% |
| 0.0 s after sending | 2014 | 0 | 96% | 99% |
| 0.1 s after sending | 2014 | 0 | 93% | 98% |
| 0.25 s after sending | 2014 | 0 | 93% | 98% |
| 0.5 s after sending | 2014 | 0 | 92% | 98% |
| 1.0 s after sending | 2014 | 0 | 86% | 96% |
| 2.0 s after sending | 2014 | 0 | 51% | 58% |
| 4.0 s after sending | 2014 | 102,240 | 2% | 2% |

Middle values: round trip 112 ms, order sent 21.0 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1722 windows, from a later HTTP look in 292.

Windows: cancelled 141, kept 1873, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1602 | 27 | 1573 (0) | $811.19 | $+380.79 | +46.9% | -4% to +101% |
| Main with 5 shares | 1602 | 27 | 1573 (0) | $81.35 | $+53.65 | +65.9% | +17% to +112% |
| Every window, real place in the queue | 1722 | 29 | 1687 (0) | $870.19 | $+421.79 | +48.5% | -3% to +106% |
| Every window, always first (ideal, not reachable) | 1722 | 30 | 1690 (0) | $872.31 | $+431.27 | +49.4% | -2% to +107% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
