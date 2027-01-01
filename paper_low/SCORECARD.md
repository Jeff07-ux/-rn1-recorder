# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 05:22 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2068 | 0 | 93% | 98% |
| 0.0 s after sending | 2068 | 0 | 96% | 99% |
| 0.1 s after sending | 2068 | 0 | 93% | 98% |
| 0.25 s after sending | 2068 | 0 | 93% | 98% |
| 0.5 s after sending | 2068 | 0 | 91% | 98% |
| 1.0 s after sending | 2068 | 0 | 86% | 95% |
| 2.0 s after sending | 2068 | 0 | 51% | 58% |
| 4.0 s after sending | 2068 | 102,191 | 2% | 3% |

Middle values: round trip 113 ms, order sent 21.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1763 windows, from a later HTTP look in 305.

Windows: cancelled 150, kept 1918, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1655 | 27 | 1620 (0) | $834.69 | $+357.29 | +42.8% | -10% to +95% |
| Main with 5 shares | 1655 | 27 | 1620 (0) | $83.70 | $+51.30 | +61.3% | +13% to +106% |
| Every window, real place in the queue | 1777 | 29 | 1736 (0) | $894.69 | $+397.29 | +44.4% | -9% to +101% |
| Every window, always first (ideal, not reachable) | 1777 | 30 | 1739 (0) | $896.81 | $+406.77 | +45.4% | -8% to +102% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
