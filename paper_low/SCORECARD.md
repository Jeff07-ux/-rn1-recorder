# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 03:56 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1189 | 0 | 92% | 97% |
| 0.0 s after sending | 1189 | 0 | 96% | 98% |
| 0.1 s after sending | 1189 | 0 | 92% | 97% |
| 0.25 s after sending | 1189 | 0 | 92% | 97% |
| 0.5 s after sending | 1189 | 0 | 91% | 97% |
| 1.0 s after sending | 1189 | 0 | 85% | 95% |
| 2.0 s after sending | 1189 | 968 | 44% | 50% |
| 4.0 s after sending | 1189 | 102,211 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 985 windows, from a later HTTP look in 204.

Windows: cancelled 94, kept 1095.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 819 | 18 | 799 (0) | $416.80 | $+443.22 | +106.3% | after 5 days |
| Main with 5 shares | 819 | 18 | 799 (0) | $41.75 | $+48.25 | +115.6% | after 5 days |
| Every window, real place in the queue | 896 | 20 | 870 (0) | $454.30 | $+505.72 | +111.3% | after 5 days |
| Every window, always first (ideal, not reachable) | 896 | 21 | 873 (0) | $456.42 | $+515.20 | +112.9% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
