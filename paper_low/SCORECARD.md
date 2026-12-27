# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 09:36 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 681 | 0 | 92% | 97% |
| 0.0 s after sending | 681 | 0 | 96% | 98% |
| 0.1 s after sending | 681 | 0 | 92% | 97% |
| 0.25 s after sending | 681 | 0 | 92% | 97% |
| 0.5 s after sending | 681 | 0 | 90% | 97% |
| 1.0 s after sending | 681 | 0 | 85% | 94% |
| 2.0 s after sending | 681 | 1,068 | 43% | 49% |
| 4.0 s after sending | 681 | 102,223 | 2% | 2% |

Middle values: round trip 112 ms, order sent 19.5 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 580 windows, from a later HTTP look in 101.

Windows: cancelled 55, kept 626.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 366 | 8 | 357 (0) | $185.80 | $+174.22 | +93.8% | after 5 days |
| Main with 5 shares | 366 | 8 | 357 (0) | $18.65 | $+21.35 | +114.5% | after 5 days |
| Every window, real place in the queue | 388 | 8 | 376 (0) | $195.30 | $+164.72 | +84.3% | after 5 days |
| Every window, always first (ideal, not reachable) | 388 | 8 | 379 (0) | $196.80 | $+163.22 | +82.9% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
