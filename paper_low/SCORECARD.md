# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 23:17 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1709 | 0 | 93% | 98% |
| 0.0 s after sending | 1709 | 0 | 96% | 98% |
| 0.1 s after sending | 1709 | 0 | 93% | 98% |
| 0.25 s after sending | 1709 | 0 | 93% | 98% |
| 0.5 s after sending | 1709 | 0 | 92% | 98% |
| 1.0 s after sending | 1709 | 0 | 86% | 95% |
| 2.0 s after sending | 1709 | 275 | 49% | 55% |
| 4.0 s after sending | 1709 | 102,338 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1448 windows, from a later HTTP look in 261.

Windows: cancelled 119, kept 1590.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1309 | 25 | 1282 (0) | $664.06 | $+464.90 | +70.0% | +30% to +118% |
| Main with 5 shares | 1309 | 25 | 1282 (0) | $66.60 | $+58.40 | +87.7% | +46% to +130% |
| Every window, real place in the queue | 1416 | 27 | 1383 (0) | $716.56 | $+512.40 | +71.5% | +34% to +125% |
| Every window, always first (ideal, not reachable) | 1416 | 28 | 1386 (0) | $718.68 | $+521.88 | +72.6% | +36% to +124% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
