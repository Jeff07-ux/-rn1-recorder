# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 03:12 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1756 | 0 | 93% | 98% |
| 0.0 s after sending | 1756 | 0 | 96% | 98% |
| 0.1 s after sending | 1756 | 0 | 93% | 98% |
| 0.25 s after sending | 1756 | 0 | 93% | 98% |
| 0.5 s after sending | 1756 | 0 | 92% | 98% |
| 1.0 s after sending | 1756 | 0 | 87% | 96% |
| 2.0 s after sending | 1756 | 181 | 49% | 56% |
| 4.0 s after sending | 1756 | 102,354 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1492 windows, from a later HTTP look in 264.

Windows: cancelled 122, kept 1634.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1354 | 25 | 1327 (0) | $686.56 | $+442.40 | +64.4% | +21% to +111% |
| Main with 5 shares | 1354 | 25 | 1327 (0) | $68.85 | $+56.15 | +81.6% | +41% to +122% |
| Every window, real place in the queue | 1463 | 27 | 1430 (0) | $740.06 | $+488.90 | +66.1% | +23% to +117% |
| Every window, always first (ideal, not reachable) | 1463 | 28 | 1433 (0) | $742.18 | $+498.38 | +67.2% | +25% to +117% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
