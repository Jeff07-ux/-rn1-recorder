# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 25 Dec 2026 00:56 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Too early: 1 windows raced, at least 100 needed for the first look.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1 | 0 | 100% | 100% |
| 0.0 s after sending | 1 | 0 | 100% | 100% |
| 0.1 s after sending | 1 | 0 | 100% | 100% |
| 0.25 s after sending | 1 | 0 | 100% | 100% |
| 0.5 s after sending | 1 | 0 | 100% | 100% |
| 1.0 s after sending | 1 | 0 | 100% | 100% |
| 2.0 s after sending | 1 | 106,615 | 0% | 0% |
| 4.0 s after sending | 1 | 102,516 | 0% | 0% |

Middle values: round trip 108 ms, order sent 22.4 s after the 5-minute mark, our clock is 3 ms behind the exchange (corrected).
Queue read from the live book in 1 windows, from a later HTTP look in 0.

Windows: kept 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 0 | 0 | 0 (0) | $0.00 | $+0.00 | - | after 5 days |
| Main with 5 shares | 0 | 0 | 0 (0) | $0.00 | $+0.00 | - | after 5 days |
| Every window, real place in the queue | 0 | 0 | 0 (0) | $0.00 | $+0.00 | - | after 5 days |
| Every window, always first (ideal, not reachable) | 0 | 0 | 0 (0) | $0.00 | $+0.00 | - | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
