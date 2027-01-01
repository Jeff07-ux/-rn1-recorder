# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 06:11 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2078 | 0 | 93% | 98% |
| 0.0 s after sending | 2078 | 0 | 96% | 99% |
| 0.1 s after sending | 2078 | 0 | 93% | 98% |
| 0.25 s after sending | 2078 | 0 | 93% | 98% |
| 0.5 s after sending | 2078 | 0 | 91% | 98% |
| 1.0 s after sending | 2078 | 0 | 86% | 95% |
| 2.0 s after sending | 2078 | 0 | 51% | 58% |
| 4.0 s after sending | 2078 | 102,181 | 2% | 3% |

Middle values: round trip 113 ms, order sent 21.3 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1771 windows, from a later HTTP look in 307.

Windows: cancelled 152, kept 1926, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1664 | 27 | 1629 (0) | $839.19 | $+352.79 | +42.0% | -10% to +94% |
| Main with 5 shares | 1664 | 27 | 1629 (0) | $84.15 | $+50.85 | +60.4% | +12% to +106% |
| Every window, real place in the queue | 1787 | 29 | 1746 (0) | $899.69 | $+392.29 | +43.6% | -10% to +100% |
| Every window, always first (ideal, not reachable) | 1787 | 30 | 1749 (0) | $901.81 | $+401.77 | +44.6% | -9% to +101% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
