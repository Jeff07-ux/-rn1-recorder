# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 05:42 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1786 | 0 | 93% | 98% |
| 0.0 s after sending | 1786 | 0 | 97% | 98% |
| 0.1 s after sending | 1786 | 0 | 93% | 98% |
| 0.25 s after sending | 1786 | 0 | 93% | 98% |
| 0.5 s after sending | 1786 | 0 | 92% | 98% |
| 1.0 s after sending | 1786 | 0 | 87% | 96% |
| 2.0 s after sending | 1786 | 168 | 50% | 56% |
| 4.0 s after sending | 1786 | 102,375 | 2% | 3% |

Middle values: round trip 110 ms, order sent 20.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1520 windows, from a later HTTP look in 266.

Windows: cancelled 122, kept 1664.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1384 | 25 | 1357 (0) | $701.56 | $+427.40 | +60.9% | +14% to +107% |
| Main with 5 shares | 1384 | 25 | 1357 (0) | $70.35 | $+54.65 | +77.7% | +32% to +119% |
| Every window, real place in the queue | 1493 | 27 | 1460 (0) | $755.06 | $+473.90 | +62.8% | +17% to +115% |
| Every window, always first (ideal, not reachable) | 1493 | 28 | 1463 (0) | $757.18 | $+483.38 | +63.8% | +18% to +115% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
