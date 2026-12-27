# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 17:56 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (91% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 781 | 0 | 91% | 97% |
| 0.0 s after sending | 781 | 0 | 95% | 97% |
| 0.1 s after sending | 781 | 0 | 91% | 97% |
| 0.25 s after sending | 781 | 0 | 91% | 97% |
| 0.5 s after sending | 781 | 0 | 89% | 96% |
| 1.0 s after sending | 781 | 0 | 84% | 93% |
| 2.0 s after sending | 781 | 1,051 | 43% | 50% |
| 4.0 s after sending | 781 | 102,211 | 3% | 3% |

Middle values: round trip 120 ms, order sent 19.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 649 windows, from a later HTTP look in 132.

Windows: cancelled 70, kept 711.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 458 | 9 | 448 (0) | $232.30 | $+177.72 | +76.5% | after 5 days |
| Main with 5 shares | 458 | 9 | 448 (0) | $23.30 | $+21.70 | +93.1% | after 5 days |
| Every window, real place in the queue | 488 | 10 | 474 (0) | $246.30 | $+213.72 | +86.8% | after 5 days |
| Every window, always first (ideal, not reachable) | 488 | 10 | 477 (0) | $247.80 | $+212.22 | +85.6% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
