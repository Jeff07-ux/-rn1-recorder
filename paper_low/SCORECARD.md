# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 11:26 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 415 | 0 | 94% | 98% |
| 0.0 s after sending | 415 | 0 | 96% | 98% |
| 0.1 s after sending | 415 | 0 | 94% | 98% |
| 0.25 s after sending | 415 | 0 | 94% | 98% |
| 0.5 s after sending | 415 | 0 | 93% | 98% |
| 1.0 s after sending | 415 | 0 | 87% | 95% |
| 2.0 s after sending | 415 | 872 | 46% | 51% |
| 4.0 s after sending | 415 | 102,122 | 2% | 2% |

Middle values: round trip 107 ms, order sent 19.2 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 367 windows, from a later HTTP look in 48.

Windows: cancelled 23, kept 392.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 115 | 3 | 111 (0) | $58.10 | $+51.92 | +89.4% | after 5 days |
| Main with 5 shares | 115 | 3 | 111 (0) | $5.85 | $+9.15 | +156.4% | after 5 days |
| Every window, real place in the queue | 122 | 3 | 116 (0) | $60.60 | $+49.42 | +81.6% | after 5 days |
| Every window, always first (ideal, not reachable) | 122 | 3 | 118 (0) | $61.60 | $+48.42 | +78.6% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
