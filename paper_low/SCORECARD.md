# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 12:22 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1290 | 0 | 92% | 98% |
| 0.0 s after sending | 1290 | 0 | 96% | 98% |
| 0.1 s after sending | 1290 | 0 | 92% | 98% |
| 0.25 s after sending | 1290 | 0 | 92% | 98% |
| 0.5 s after sending | 1290 | 0 | 91% | 97% |
| 1.0 s after sending | 1290 | 0 | 85% | 94% |
| 2.0 s after sending | 1290 | 967 | 44% | 50% |
| 4.0 s after sending | 1290 | 102,211 | 3% | 3% |

Middle values: round trip 109 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1069 windows, from a later HTTP look in 221.

Windows: cancelled 101, kept 1189.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 911 | 19 | 890 (0) | $462.87 | $+447.15 | +96.6% | after 5 days |
| Main with 5 shares | 911 | 19 | 890 (0) | $46.40 | $+48.60 | +104.7% | after 5 days |
| Every window, real place in the queue | 997 | 21 | 970 (0) | $504.87 | $+505.15 | +100.1% | after 5 days |
| Every window, always first (ideal, not reachable) | 997 | 22 | 973 (0) | $506.99 | $+514.63 | +101.5% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
