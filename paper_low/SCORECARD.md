# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 27 Dec 2026 03:41 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 2.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 610 | 0 | 92% | 97% |
| 0.0 s after sending | 610 | 0 | 96% | 98% |
| 0.1 s after sending | 610 | 0 | 92% | 97% |
| 0.25 s after sending | 610 | 0 | 92% | 97% |
| 0.5 s after sending | 610 | 0 | 90% | 97% |
| 1.0 s after sending | 610 | 0 | 85% | 95% |
| 2.0 s after sending | 610 | 997 | 43% | 50% |
| 4.0 s after sending | 610 | 102,254 | 1% | 1% |

Middle values: round trip 111 ms, order sent 19.3 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 529 windows, from a later HTTP look in 81.

Windows: cancelled 46, kept 564.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 299 | 6 | 292 (0) | $151.30 | $+108.72 | +71.9% | after 5 days |
| Main with 5 shares | 299 | 6 | 292 (0) | $15.20 | $+14.80 | +97.4% | after 5 days |
| Every window, real place in the queue | 317 | 6 | 308 (0) | $159.30 | $+100.72 | +63.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 317 | 6 | 310 (0) | $160.30 | $+99.72 | +62.2% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
