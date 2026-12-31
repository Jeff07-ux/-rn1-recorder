# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 02:17 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1745 | 0 | 93% | 98% |
| 0.0 s after sending | 1745 | 0 | 96% | 98% |
| 0.1 s after sending | 1745 | 0 | 93% | 98% |
| 0.25 s after sending | 1745 | 0 | 93% | 98% |
| 0.5 s after sending | 1745 | 0 | 92% | 98% |
| 1.0 s after sending | 1745 | 0 | 86% | 96% |
| 2.0 s after sending | 1745 | 184 | 49% | 56% |
| 4.0 s after sending | 1745 | 102,345 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1481 windows, from a later HTTP look in 264.

Windows: cancelled 122, kept 1623.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1344 | 25 | 1317 (0) | $681.56 | $+447.40 | +65.6% | +24% to +113% |
| Main with 5 shares | 1344 | 25 | 1317 (0) | $68.35 | $+56.65 | +82.9% | +42% to +122% |
| Every window, real place in the queue | 1452 | 27 | 1419 (0) | $734.56 | $+494.40 | +67.3% | +25% to +118% |
| Every window, always first (ideal, not reachable) | 1452 | 28 | 1422 (0) | $736.68 | $+503.88 | +68.4% | +26% to +119% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
