# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 17:50 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (91% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 780 | 0 | 91% | 97% |
| 0.0 s after sending | 780 | 0 | 95% | 97% |
| 0.1 s after sending | 780 | 0 | 91% | 97% |
| 0.25 s after sending | 780 | 0 | 91% | 97% |
| 0.5 s after sending | 780 | 0 | 89% | 96% |
| 1.0 s after sending | 780 | 0 | 84% | 93% |
| 2.0 s after sending | 780 | 1,048 | 43% | 50% |
| 4.0 s after sending | 780 | 102,215 | 3% | 3% |

Middle values: round trip 120 ms, order sent 19.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 648 windows, from a later HTTP look in 132.

Windows: cancelled 70, kept 710.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 456 | 9 | 446 (0) | $231.30 | $+178.72 | +77.3% | after 5 days |
| Main with 5 shares | 456 | 9 | 446 (0) | $23.20 | $+21.80 | +94.0% | after 5 days |
| Every window, real place in the queue | 486 | 10 | 472 (0) | $245.30 | $+214.72 | +87.5% | after 5 days |
| Every window, always first (ideal, not reachable) | 486 | 10 | 475 (0) | $246.80 | $+213.22 | +86.4% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
