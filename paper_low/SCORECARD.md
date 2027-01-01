# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 02:22 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2033 | 0 | 93% | 98% |
| 0.0 s after sending | 2033 | 0 | 96% | 99% |
| 0.1 s after sending | 2033 | 0 | 93% | 98% |
| 0.25 s after sending | 2033 | 0 | 93% | 98% |
| 0.5 s after sending | 2033 | 0 | 91% | 98% |
| 1.0 s after sending | 2033 | 0 | 86% | 96% |
| 2.0 s after sending | 2033 | 0 | 51% | 58% |
| 4.0 s after sending | 2033 | 102,221 | 2% | 2% |

Middle values: round trip 112 ms, order sent 21.1 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1738 windows, from a later HTTP look in 295.

Windows: cancelled 143, kept 1890, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1619 | 27 | 1589 (0) | $819.19 | $+372.79 | +45.5% | -6% to +98% |
| Main with 5 shares | 1619 | 27 | 1589 (0) | $82.15 | $+52.85 | +64.3% | +15% to +109% |
| Every window, real place in the queue | 1741 | 29 | 1705 (0) | $879.19 | $+412.79 | +47.0% | -6% to +104% |
| Every window, always first (ideal, not reachable) | 1741 | 30 | 1708 (0) | $881.31 | $+422.27 | +47.9% | -5% to +105% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
