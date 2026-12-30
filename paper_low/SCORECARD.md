# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 00:01 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1430 | 0 | 93% | 98% |
| 0.0 s after sending | 1430 | 0 | 96% | 98% |
| 0.1 s after sending | 1430 | 0 | 93% | 98% |
| 0.25 s after sending | 1430 | 0 | 93% | 98% |
| 0.5 s after sending | 1430 | 0 | 91% | 97% |
| 1.0 s after sending | 1430 | 0 | 86% | 95% |
| 2.0 s after sending | 1430 | 773 | 46% | 52% |
| 4.0 s after sending | 1430 | 102,220 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1198 windows, from a later HTTP look in 232.

Windows: cancelled 107, kept 1323.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1042 | 20 | 1020 (0) | $528.87 | $+431.15 | +81.5% | after 5 days |
| Main with 5 shares | 1042 | 20 | 1020 (0) | $53.00 | $+47.00 | +88.7% | after 5 days |
| Every window, real place in the queue | 1136 | 22 | 1108 (0) | $574.87 | $+485.15 | +84.4% | after 5 days |
| Every window, always first (ideal, not reachable) | 1136 | 23 | 1111 (0) | $576.99 | $+494.63 | +85.7% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
