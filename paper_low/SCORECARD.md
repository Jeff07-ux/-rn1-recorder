# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 01:22 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2021 | 0 | 93% | 98% |
| 0.0 s after sending | 2021 | 0 | 96% | 99% |
| 0.1 s after sending | 2021 | 0 | 93% | 98% |
| 0.25 s after sending | 2021 | 0 | 93% | 98% |
| 0.5 s after sending | 2021 | 0 | 91% | 98% |
| 1.0 s after sending | 2021 | 0 | 86% | 96% |
| 2.0 s after sending | 2021 | 0 | 51% | 58% |
| 4.0 s after sending | 2021 | 102,231 | 2% | 2% |

Middle values: round trip 112 ms, order sent 21.1 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1727 windows, from a later HTTP look in 294.

Windows: cancelled 142, kept 1879, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1609 | 27 | 1580 (0) | $814.69 | $+377.29 | +46.3% | -5% to +100% |
| Main with 5 shares | 1609 | 27 | 1580 (0) | $81.70 | $+53.30 | +65.2% | +16% to +110% |
| Every window, real place in the queue | 1729 | 29 | 1694 (0) | $873.69 | $+418.29 | +47.9% | -4% to +106% |
| Every window, always first (ideal, not reachable) | 1729 | 30 | 1697 (0) | $875.81 | $+427.77 | +48.8% | -3% to +106% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
