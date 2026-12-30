# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 06:02 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1502 | 0 | 93% | 98% |
| 0.0 s after sending | 1502 | 0 | 96% | 98% |
| 0.1 s after sending | 1502 | 0 | 93% | 98% |
| 0.25 s after sending | 1502 | 0 | 93% | 98% |
| 0.5 s after sending | 1502 | 0 | 91% | 98% |
| 1.0 s after sending | 1502 | 0 | 86% | 95% |
| 2.0 s after sending | 1502 | 675 | 47% | 53% |
| 4.0 s after sending | 1502 | 102,252 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1262 windows, from a later HTTP look in 240.

Windows: cancelled 109, kept 1393.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1113 | 21 | 1090 (0) | $564.74 | $+431.59 | +76.4% | +28% to +128% |
| Main with 5 shares | 1113 | 21 | 1090 (0) | $56.60 | $+48.40 | +85.5% | +36% to +132% |
| Every window, real place in the queue | 1209 | 23 | 1180 (0) | $611.74 | $+484.59 | +79.2% | +37% to +132% |
| Every window, always first (ideal, not reachable) | 1209 | 24 | 1183 (0) | $613.85 | $+494.08 | +80.5% | +41% to +132% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
