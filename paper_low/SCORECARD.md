# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 03:06 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1755 | 0 | 93% | 98% |
| 0.0 s after sending | 1755 | 0 | 96% | 98% |
| 0.1 s after sending | 1755 | 0 | 93% | 98% |
| 0.25 s after sending | 1755 | 0 | 93% | 98% |
| 0.5 s after sending | 1755 | 0 | 92% | 98% |
| 1.0 s after sending | 1755 | 0 | 86% | 96% |
| 2.0 s after sending | 1755 | 184 | 49% | 56% |
| 4.0 s after sending | 1755 | 102,354 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1491 windows, from a later HTTP look in 264.

Windows: cancelled 122, kept 1633.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1353 | 25 | 1326 (0) | $686.06 | $+442.90 | +64.6% | +22% to +112% |
| Main with 5 shares | 1353 | 25 | 1326 (0) | $68.80 | $+56.20 | +81.7% | +41% to +122% |
| Every window, real place in the queue | 1462 | 27 | 1429 (0) | $739.56 | $+489.40 | +66.2% | +23% to +117% |
| Every window, always first (ideal, not reachable) | 1462 | 28 | 1432 (0) | $741.68 | $+498.88 | +67.3% | +25% to +118% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
