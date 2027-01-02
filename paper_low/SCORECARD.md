# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 11:21 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2428 | 0 | 92% | 98% |
| 0.0 s after sending | 2428 | 0 | 96% | 99% |
| 0.1 s after sending | 2428 | 0 | 92% | 98% |
| 0.25 s after sending | 2428 | 0 | 92% | 98% |
| 0.5 s after sending | 2428 | 0 | 90% | 98% |
| 1.0 s after sending | 2428 | 0 | 85% | 95% |
| 2.0 s after sending | 2428 | 3 | 50% | 58% |
| 4.0 s after sending | 2428 | 101,895 | 2% | 2% |

Middle values: round trip 113 ms, order sent 24.5 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 2052 windows, from a later HTTP look in 376.

Windows: cancelled 199, kept 2229, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1968 | 33 | 1926 (0) | $993.09 | $+471.11 | +47.4% | +4% to +92% |
| Main with 5 shares | 1968 | 33 | 1926 (0) | $99.60 | $+65.40 | +65.7% | +25% to +104% |
| Every window, real place in the queue | 2135 | 35 | 2087 (0) | $1075.59 | $+488.61 | +45.4% | +2% to +93% |
| Every window, always first (ideal, not reachable) | 2135 | 37 | 2089 (0) | $1078.21 | $+547.59 | +50.8% | +6% to +97% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
