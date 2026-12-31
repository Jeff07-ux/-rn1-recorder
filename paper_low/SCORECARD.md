# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 00:47 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1727 | 0 | 93% | 98% |
| 0.0 s after sending | 1727 | 0 | 96% | 98% |
| 0.1 s after sending | 1727 | 0 | 93% | 98% |
| 0.25 s after sending | 1727 | 0 | 93% | 98% |
| 0.5 s after sending | 1727 | 0 | 92% | 98% |
| 1.0 s after sending | 1727 | 0 | 86% | 95% |
| 2.0 s after sending | 1727 | 184 | 49% | 55% |
| 4.0 s after sending | 1727 | 102,341 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1466 windows, from a later HTTP look in 261.

Windows: cancelled 120, kept 1607.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1327 | 25 | 1300 (0) | $673.06 | $+455.90 | +67.7% | +27% to +117% |
| Main with 5 shares | 1327 | 25 | 1300 (0) | $67.50 | $+57.50 | +85.2% | +44% to +123% |
| Every window, real place in the queue | 1434 | 27 | 1401 (0) | $725.56 | $+503.40 | +69.4% | +29% to +123% |
| Every window, always first (ideal, not reachable) | 1434 | 28 | 1404 (0) | $727.68 | $+512.88 | +70.5% | +31% to +123% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
