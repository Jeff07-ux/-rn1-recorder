# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 28 Dec 2026 12:11 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (91% of windows). Money: wait for 14 settled days, now 3.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1000 | 0 | 91% | 97% |
| 0.0 s after sending | 1000 | 0 | 95% | 97% |
| 0.1 s after sending | 1000 | 0 | 91% | 97% |
| 0.25 s after sending | 1000 | 0 | 91% | 97% |
| 0.5 s after sending | 1000 | 0 | 90% | 97% |
| 1.0 s after sending | 1000 | 0 | 84% | 94% |
| 2.0 s after sending | 1000 | 962 | 44% | 50% |
| 4.0 s after sending | 1000 | 102,231 | 2% | 3% |

Middle values: round trip 112 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 828 windows, from a later HTTP look in 172.

Windows: cancelled 86, kept 914.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 649 | 14 | 634 (0) | $330.30 | $+329.72 | +99.8% | after 5 days |
| Main with 5 shares | 649 | 14 | 634 (0) | $33.10 | $+36.90 | +111.5% | after 5 days |
| Every window, real place in the queue | 707 | 16 | 686 (0) | $358.30 | $+401.72 | +112.1% | after 5 days |
| Every window, always first (ideal, not reachable) | 707 | 16 | 690 (0) | $360.30 | $+399.72 | +110.9% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
