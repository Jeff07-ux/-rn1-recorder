# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 20:27 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1962 | 0 | 93% | 98% |
| 0.0 s after sending | 1962 | 0 | 96% | 99% |
| 0.1 s after sending | 1962 | 0 | 93% | 98% |
| 0.25 s after sending | 1962 | 0 | 93% | 98% |
| 0.5 s after sending | 1962 | 0 | 92% | 98% |
| 1.0 s after sending | 1962 | 0 | 86% | 96% |
| 2.0 s after sending | 1962 | 0 | 51% | 58% |
| 4.0 s after sending | 1962 | 102,287 | 2% | 3% |

Middle values: round trip 111 ms, order sent 20.9 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1674 windows, from a later HTTP look in 288.

Windows: cancelled 138, kept 1824, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1551 | 27 | 1522 (0) | $785.69 | $+406.29 | +51.7% | +3% to +104% |
| Main with 5 shares | 1551 | 27 | 1522 (0) | $78.80 | $+56.20 | +71.3% | +28% to +112% |
| Every window, real place in the queue | 1670 | 29 | 1635 (0) | $844.19 | $+447.79 | +53.0% | +3% to +107% |
| Every window, always first (ideal, not reachable) | 1670 | 30 | 1638 (0) | $846.31 | $+457.27 | +54.0% | +4% to +109% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
