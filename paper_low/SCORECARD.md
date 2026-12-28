# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 28 Dec 2026 19:06 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 3.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1083 | 0 | 92% | 97% |
| 0.0 s after sending | 1083 | 0 | 95% | 98% |
| 0.1 s after sending | 1083 | 0 | 92% | 97% |
| 0.25 s after sending | 1083 | 0 | 92% | 97% |
| 0.5 s after sending | 1083 | 0 | 90% | 97% |
| 1.0 s after sending | 1083 | 0 | 84% | 94% |
| 2.0 s after sending | 1083 | 978 | 44% | 50% |
| 4.0 s after sending | 1083 | 102,223 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 897 windows, from a later HTTP look in 186.

Windows: cancelled 92, kept 991.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 719 | 15 | 703 (0) | $365.80 | $+344.22 | +94.1% | after 5 days |
| Main with 5 shares | 719 | 15 | 703 (0) | $36.65 | $+38.35 | +104.6% | after 5 days |
| Every window, real place in the queue | 790 | 17 | 768 (0) | $400.30 | $+409.72 | +102.4% | after 5 days |
| Every window, always first (ideal, not reachable) | 790 | 17 | 772 (0) | $402.30 | $+407.72 | +101.3% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
