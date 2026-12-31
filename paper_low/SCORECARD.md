# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 08:12 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1816 | 0 | 93% | 98% |
| 0.0 s after sending | 1816 | 0 | 96% | 99% |
| 0.1 s after sending | 1816 | 0 | 93% | 98% |
| 0.25 s after sending | 1816 | 0 | 93% | 98% |
| 0.5 s after sending | 1816 | 0 | 92% | 98% |
| 1.0 s after sending | 1816 | 0 | 87% | 96% |
| 2.0 s after sending | 1816 | 103 | 50% | 56% |
| 4.0 s after sending | 1816 | 102,389 | 2% | 3% |

Middle values: round trip 109 ms, order sent 20.7 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1545 windows, from a later HTTP look in 271.

Windows: cancelled 126, kept 1690.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1413 | 26 | 1385 (0) | $716.56 | $+462.40 | +64.5% | +26% to +109% |
| Main with 5 shares | 1413 | 26 | 1385 (0) | $71.85 | $+58.15 | +80.9% | +42% to +120% |
| Every window, real place in the queue | 1523 | 28 | 1489 (0) | $770.56 | $+508.40 | +66.0% | +27% to +116% |
| Every window, always first (ideal, not reachable) | 1523 | 29 | 1492 (0) | $772.68 | $+517.88 | +67.0% | +28% to +115% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
