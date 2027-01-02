# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 09:51 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 8.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2410 | 0 | 92% | 98% |
| 0.0 s after sending | 2410 | 0 | 96% | 99% |
| 0.1 s after sending | 2410 | 0 | 92% | 98% |
| 0.25 s after sending | 2410 | 0 | 92% | 98% |
| 0.5 s after sending | 2410 | 0 | 90% | 98% |
| 1.0 s after sending | 2410 | 0 | 85% | 95% |
| 2.0 s after sending | 2410 | 42 | 50% | 57% |
| 4.0 s after sending | 2410 | 101,912 | 2% | 2% |

Middle values: round trip 113 ms, order sent 24.4 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 2036 windows, from a later HTTP look in 374.

Windows: cancelled 197, kept 2213, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1953 | 33 | 1911 (0) | $985.91 | $+478.29 | +48.5% | +6% to +93% |
| Main with 5 shares | 1953 | 33 | 1911 (0) | $98.85 | $+66.15 | +66.9% | +26% to +105% |
| Every window, real place in the queue | 2117 | 35 | 2069 (0) | $1066.91 | $+497.29 | +46.6% | +3% to +95% |
| Every window, always first (ideal, not reachable) | 2117 | 37 | 2071 (0) | $1069.53 | $+556.27 | +52.0% | +7% to +98% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
