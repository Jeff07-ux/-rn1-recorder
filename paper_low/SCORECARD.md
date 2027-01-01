# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 06:17 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2079 | 0 | 93% | 98% |
| 0.0 s after sending | 2079 | 0 | 96% | 99% |
| 0.1 s after sending | 2079 | 0 | 93% | 98% |
| 0.25 s after sending | 2079 | 0 | 93% | 98% |
| 0.5 s after sending | 2079 | 0 | 91% | 98% |
| 1.0 s after sending | 2079 | 0 | 86% | 95% |
| 2.0 s after sending | 2079 | 0 | 51% | 58% |
| 4.0 s after sending | 2079 | 102,181 | 2% | 3% |

Middle values: round trip 113 ms, order sent 21.3 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1771 windows, from a later HTTP look in 308.

Windows: cancelled 153, kept 1926, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1665 | 27 | 1630 (0) | $839.69 | $+352.29 | +42.0% | -10% to +94% |
| Main with 5 shares | 1665 | 27 | 1630 (0) | $84.20 | $+50.80 | +60.3% | +12% to +106% |
| Every window, real place in the queue | 1788 | 29 | 1747 (0) | $900.19 | $+391.79 | +43.5% | -10% to +100% |
| Every window, always first (ideal, not reachable) | 1788 | 30 | 1750 (0) | $902.31 | $+401.27 | +44.5% | -9% to +100% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
