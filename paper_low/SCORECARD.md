# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 18:22 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1650 | 0 | 93% | 98% |
| 0.0 s after sending | 1650 | 0 | 96% | 98% |
| 0.1 s after sending | 1650 | 0 | 93% | 98% |
| 0.25 s after sending | 1650 | 0 | 93% | 98% |
| 0.5 s after sending | 1650 | 0 | 91% | 98% |
| 1.0 s after sending | 1650 | 0 | 86% | 95% |
| 2.0 s after sending | 1650 | 399 | 48% | 54% |
| 4.0 s after sending | 1650 | 102,318 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.5 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1392 windows, from a later HTTP look in 258.

Windows: cancelled 117, kept 1533.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1252 | 23 | 1227 (0) | $634.79 | $+416.59 | +65.6% | +16% to +117% |
| Main with 5 shares | 1252 | 23 | 1227 (0) | $63.65 | $+51.35 | +80.7% | +37% to +126% |
| Every window, real place in the queue | 1357 | 25 | 1326 (0) | $686.29 | $+465.09 | +67.8% | +20% to +125% |
| Every window, always first (ideal, not reachable) | 1357 | 26 | 1329 (0) | $688.40 | $+474.58 | +68.9% | +20% to +124% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
