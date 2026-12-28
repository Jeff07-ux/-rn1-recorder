# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 28 Dec 2026 15:11 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 3.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1036 | 0 | 92% | 97% |
| 0.0 s after sending | 1036 | 0 | 95% | 97% |
| 0.1 s after sending | 1036 | 0 | 92% | 97% |
| 0.25 s after sending | 1036 | 0 | 92% | 97% |
| 0.5 s after sending | 1036 | 0 | 90% | 97% |
| 1.0 s after sending | 1036 | 0 | 85% | 94% |
| 2.0 s after sending | 1036 | 957 | 44% | 51% |
| 4.0 s after sending | 1036 | 102,235 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 860 windows, from a later HTTP look in 176.

Windows: cancelled 86, kept 950.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 678 | 14 | 663 (0) | $344.80 | $+315.22 | +91.4% | after 5 days |
| Main with 5 shares | 678 | 14 | 663 (0) | $34.55 | $+35.45 | +102.6% | after 5 days |
| Every window, real place in the queue | 743 | 16 | 722 (0) | $376.30 | $+383.72 | +102.0% | after 5 days |
| Every window, always first (ideal, not reachable) | 743 | 16 | 726 (0) | $378.30 | $+381.72 | +100.9% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
