# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 23:41 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1426 | 0 | 92% | 98% |
| 0.0 s after sending | 1426 | 0 | 96% | 98% |
| 0.1 s after sending | 1426 | 0 | 92% | 98% |
| 0.25 s after sending | 1426 | 0 | 92% | 98% |
| 0.5 s after sending | 1426 | 0 | 91% | 97% |
| 1.0 s after sending | 1426 | 0 | 86% | 95% |
| 2.0 s after sending | 1426 | 777 | 46% | 52% |
| 4.0 s after sending | 1426 | 102,220 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1194 windows, from a later HTTP look in 232.

Windows: cancelled 107, kept 1319.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1039 | 20 | 1017 (0) | $527.37 | $+432.65 | +82.0% | after 5 days |
| Main with 5 shares | 1039 | 20 | 1017 (0) | $52.85 | $+47.15 | +89.2% | after 5 days |
| Every window, real place in the queue | 1133 | 22 | 1105 (0) | $573.37 | $+486.65 | +84.9% | after 5 days |
| Every window, always first (ideal, not reachable) | 1133 | 23 | 1108 (0) | $575.49 | $+496.13 | +86.2% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
