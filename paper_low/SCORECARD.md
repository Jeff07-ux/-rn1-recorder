# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 09:56 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 397 | 0 | 94% | 97% |
| 0.0 s after sending | 397 | 0 | 96% | 98% |
| 0.1 s after sending | 397 | 0 | 94% | 97% |
| 0.25 s after sending | 397 | 0 | 94% | 97% |
| 0.5 s after sending | 397 | 0 | 93% | 97% |
| 1.0 s after sending | 397 | 0 | 87% | 95% |
| 2.0 s after sending | 397 | 850 | 46% | 52% |
| 4.0 s after sending | 397 | 102,122 | 2% | 2% |

Middle values: round trip 107 ms, order sent 19.1 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 350 windows, from a later HTTP look in 47.

Windows: cancelled 22, kept 375.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 100 | 3 | 96 (0) | $50.60 | $+59.42 | +117.4% | after 5 days |
| Main with 5 shares | 100 | 3 | 96 (0) | $5.10 | $+9.90 | +194.1% | after 5 days |
| Every window, real place in the queue | 104 | 3 | 98 (0) | $51.60 | $+58.42 | +113.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 104 | 3 | 100 (0) | $52.60 | $+57.42 | +109.2% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
