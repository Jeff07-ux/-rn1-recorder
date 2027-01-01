# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 15:42 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2192 | 0 | 92% | 98% |
| 0.0 s after sending | 2192 | 0 | 96% | 99% |
| 0.1 s after sending | 2192 | 0 | 92% | 98% |
| 0.25 s after sending | 2192 | 0 | 92% | 98% |
| 0.5 s after sending | 2192 | 0 | 90% | 98% |
| 1.0 s after sending | 2192 | 0 | 85% | 95% |
| 2.0 s after sending | 2192 | 156 | 50% | 57% |
| 4.0 s after sending | 2192 | 102,093 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.4 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1853 windows, from a later HTTP look in 339.

Windows: cancelled 178, kept 2014, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1769 | 27 | 1734 (0) | $891.69 | $+300.29 | +33.7% | -21% to +89% |
| Main with 5 shares | 1769 | 27 | 1734 (0) | $89.40 | $+45.60 | +51.0% | -5% to +101% |
| Every window, real place in the queue | 1901 | 29 | 1860 (0) | $956.69 | $+335.29 | +35.0% | -21% to +91% |
| Every window, always first (ideal, not reachable) | 1901 | 30 | 1863 (0) | $958.81 | $+344.77 | +36.0% | -20% to +92% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
