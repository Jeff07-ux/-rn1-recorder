# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 12:26 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 427 | 0 | 94% | 98% |
| 0.0 s after sending | 427 | 0 | 96% | 98% |
| 0.1 s after sending | 427 | 0 | 94% | 98% |
| 0.25 s after sending | 427 | 0 | 94% | 98% |
| 0.5 s after sending | 427 | 0 | 93% | 98% |
| 1.0 s after sending | 427 | 0 | 87% | 95% |
| 2.0 s after sending | 427 | 935 | 45% | 51% |
| 4.0 s after sending | 427 | 102,125 | 2% | 2% |

Middle values: round trip 108 ms, order sent 19.1 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 376 windows, from a later HTTP look in 51.

Windows: cancelled 25, kept 402.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 126 | 3 | 122 (0) | $63.60 | $+46.42 | +73.0% | after 5 days |
| Main with 5 shares | 126 | 3 | 122 (0) | $6.40 | $+8.60 | +134.4% | after 5 days |
| Every window, real place in the queue | 134 | 3 | 128 (0) | $66.60 | $+43.42 | +65.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 134 | 3 | 130 (0) | $67.60 | $+42.42 | +62.8% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
