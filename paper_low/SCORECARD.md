# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 18:56 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (91% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 793 | 0 | 91% | 97% |
| 0.0 s after sending | 793 | 0 | 95% | 97% |
| 0.1 s after sending | 793 | 0 | 91% | 97% |
| 0.25 s after sending | 793 | 0 | 91% | 97% |
| 0.5 s after sending | 793 | 0 | 89% | 96% |
| 1.0 s after sending | 793 | 0 | 84% | 94% |
| 2.0 s after sending | 793 | 1,057 | 43% | 49% |
| 4.0 s after sending | 793 | 102,219 | 3% | 3% |

Middle values: round trip 117 ms, order sent 19.8 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 659 windows, from a later HTTP look in 134.

Windows: cancelled 71, kept 722.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 469 | 9 | 459 (0) | $237.80 | $+172.22 | +72.4% | after 5 days |
| Main with 5 shares | 469 | 9 | 459 (0) | $23.85 | $+21.15 | +88.7% | after 5 days |
| Every window, real place in the queue | 500 | 10 | 486 (0) | $252.30 | $+207.72 | +82.3% | after 5 days |
| Every window, always first (ideal, not reachable) | 500 | 10 | 489 (0) | $253.80 | $+206.22 | +81.3% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
