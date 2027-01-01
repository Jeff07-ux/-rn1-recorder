# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 18:07 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2221 | 0 | 92% | 98% |
| 0.0 s after sending | 2221 | 0 | 96% | 99% |
| 0.1 s after sending | 2221 | 0 | 92% | 98% |
| 0.25 s after sending | 2221 | 0 | 92% | 98% |
| 0.5 s after sending | 2221 | 0 | 90% | 98% |
| 1.0 s after sending | 2221 | 0 | 85% | 95% |
| 2.0 s after sending | 2221 | 100 | 50% | 57% |
| 4.0 s after sending | 2221 | 102,070 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.5 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1880 windows, from a later HTTP look in 341.

Windows: cancelled 180, kept 2041, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1798 | 27 | 1763 (0) | $906.19 | $+285.79 | +31.5% | -25% to +88% |
| Main with 5 shares | 1798 | 27 | 1763 (0) | $90.85 | $+44.15 | +48.6% | -8% to +101% |
| Every window, real place in the queue | 1930 | 29 | 1889 (0) | $971.19 | $+320.79 | +33.0% | -24% to +91% |
| Every window, always first (ideal, not reachable) | 1930 | 30 | 1892 (0) | $973.31 | $+330.27 | +33.9% | -23% to +91% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
