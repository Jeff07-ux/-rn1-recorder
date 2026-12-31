# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 20:57 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1968 | 0 | 93% | 98% |
| 0.0 s after sending | 1968 | 0 | 96% | 99% |
| 0.1 s after sending | 1968 | 0 | 93% | 98% |
| 0.25 s after sending | 1968 | 0 | 93% | 98% |
| 0.5 s after sending | 1968 | 0 | 92% | 98% |
| 1.0 s after sending | 1968 | 0 | 86% | 96% |
| 2.0 s after sending | 1968 | 0 | 51% | 58% |
| 4.0 s after sending | 1968 | 102,286 | 2% | 3% |

Middle values: round trip 112 ms, order sent 21.0 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1680 windows, from a later HTTP look in 288.

Windows: cancelled 138, kept 1830, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1557 | 27 | 1528 (0) | $788.69 | $+403.29 | +51.1% | +2% to +104% |
| Main with 5 shares | 1557 | 27 | 1528 (0) | $79.10 | $+55.90 | +70.7% | +26% to +112% |
| Every window, real place in the queue | 1676 | 29 | 1641 (0) | $847.19 | $+444.79 | +52.5% | +2% to +107% |
| Every window, always first (ideal, not reachable) | 1676 | 30 | 1644 (0) | $849.31 | $+454.27 | +53.5% | +3% to +109% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
