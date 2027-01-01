# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 05:52 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2074 | 0 | 93% | 98% |
| 0.0 s after sending | 2074 | 0 | 96% | 99% |
| 0.1 s after sending | 2074 | 0 | 93% | 98% |
| 0.25 s after sending | 2074 | 0 | 93% | 98% |
| 0.5 s after sending | 2074 | 0 | 91% | 98% |
| 1.0 s after sending | 2074 | 0 | 86% | 95% |
| 2.0 s after sending | 2074 | 0 | 51% | 58% |
| 4.0 s after sending | 2074 | 102,183 | 2% | 3% |

Middle values: round trip 113 ms, order sent 21.3 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1768 windows, from a later HTTP look in 306.

Windows: cancelled 151, kept 1923, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1661 | 27 | 1626 (0) | $837.69 | $+354.29 | +42.3% | -10% to +95% |
| Main with 5 shares | 1661 | 27 | 1626 (0) | $84.00 | $+51.00 | +60.7% | +12% to +106% |
| Every window, real place in the queue | 1783 | 29 | 1742 (0) | $897.69 | $+394.29 | +43.9% | -10% to +100% |
| Every window, always first (ideal, not reachable) | 1783 | 30 | 1745 (0) | $899.81 | $+403.77 | +44.9% | -8% to +101% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
