# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 10:26 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (95% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 403 | 0 | 95% | 98% |
| 0.0 s after sending | 403 | 0 | 97% | 98% |
| 0.1 s after sending | 403 | 0 | 95% | 98% |
| 0.25 s after sending | 403 | 0 | 95% | 98% |
| 0.5 s after sending | 403 | 0 | 93% | 98% |
| 1.0 s after sending | 403 | 0 | 88% | 95% |
| 2.0 s after sending | 403 | 864 | 46% | 52% |
| 4.0 s after sending | 403 | 102,122 | 2% | 2% |

Middle values: round trip 107 ms, order sent 19.2 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 356 windows, from a later HTTP look in 47.

Windows: cancelled 22, kept 381.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 105 | 3 | 101 (0) | $53.10 | $+56.92 | +107.2% | after 5 days |
| Main with 5 shares | 105 | 3 | 101 (0) | $5.35 | $+9.65 | +180.4% | after 5 days |
| Every window, real place in the queue | 110 | 3 | 104 (0) | $54.60 | $+55.42 | +101.5% | after 5 days |
| Every window, always first (ideal, not reachable) | 110 | 3 | 106 (0) | $55.60 | $+54.42 | +97.9% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
