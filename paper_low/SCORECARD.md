# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 23:47 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1715 | 0 | 93% | 98% |
| 0.0 s after sending | 1715 | 0 | 96% | 98% |
| 0.1 s after sending | 1715 | 0 | 93% | 98% |
| 0.25 s after sending | 1715 | 0 | 93% | 98% |
| 0.5 s after sending | 1715 | 0 | 92% | 98% |
| 1.0 s after sending | 1715 | 0 | 86% | 95% |
| 2.0 s after sending | 1715 | 273 | 49% | 55% |
| 4.0 s after sending | 1715 | 102,337 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1454 windows, from a later HTTP look in 261.

Windows: cancelled 120, kept 1595.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1315 | 25 | 1288 (0) | $667.06 | $+461.90 | +69.2% | +29% to +117% |
| Main with 5 shares | 1315 | 25 | 1288 (0) | $66.90 | $+58.10 | +86.8% | +45% to +128% |
| Every window, real place in the queue | 1422 | 27 | 1389 (0) | $719.56 | $+509.40 | +70.8% | +33% to +125% |
| Every window, always first (ideal, not reachable) | 1422 | 28 | 1392 (0) | $721.68 | $+518.88 | +71.9% | +35% to +124% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
