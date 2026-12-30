# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 16:22 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1626 | 0 | 93% | 98% |
| 0.0 s after sending | 1626 | 0 | 96% | 98% |
| 0.1 s after sending | 1626 | 0 | 93% | 98% |
| 0.25 s after sending | 1626 | 0 | 93% | 98% |
| 0.5 s after sending | 1626 | 0 | 91% | 98% |
| 1.0 s after sending | 1626 | 0 | 86% | 95% |
| 2.0 s after sending | 1626 | 476 | 48% | 54% |
| 4.0 s after sending | 1626 | 102,309 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.4 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1370 windows, from a later HTTP look in 256.

Windows: cancelled 117, kept 1509.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1230 | 23 | 1205 (0) | $623.79 | $+427.59 | +68.5% | +21% to +119% |
| Main with 5 shares | 1230 | 23 | 1205 (0) | $62.55 | $+52.45 | +83.9% | +40% to +128% |
| Every window, real place in the queue | 1333 | 25 | 1302 (0) | $674.29 | $+477.09 | +70.8% | +24% to +125% |
| Every window, always first (ideal, not reachable) | 1333 | 26 | 1305 (0) | $676.40 | $+486.58 | +71.9% | +27% to +124% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
