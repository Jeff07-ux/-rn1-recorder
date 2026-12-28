# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 28 Dec 2026 18:06 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 3.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1071 | 0 | 92% | 97% |
| 0.0 s after sending | 1071 | 0 | 95% | 97% |
| 0.1 s after sending | 1071 | 0 | 92% | 97% |
| 0.25 s after sending | 1071 | 0 | 92% | 97% |
| 0.5 s after sending | 1071 | 0 | 90% | 97% |
| 1.0 s after sending | 1071 | 0 | 85% | 94% |
| 2.0 s after sending | 1071 | 965 | 44% | 51% |
| 4.0 s after sending | 1071 | 102,231 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 889 windows, from a later HTTP look in 182.

Windows: cancelled 89, kept 982.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 709 | 15 | 693 (0) | $360.80 | $+349.22 | +96.8% | after 5 days |
| Main with 5 shares | 709 | 15 | 693 (0) | $36.15 | $+38.85 | +107.5% | after 5 days |
| Every window, real place in the queue | 778 | 17 | 756 (0) | $394.30 | $+415.72 | +105.4% | after 5 days |
| Every window, always first (ideal, not reachable) | 778 | 17 | 760 (0) | $396.30 | $+413.72 | +104.4% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
