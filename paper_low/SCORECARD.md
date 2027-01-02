# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 02 Jan 2027 00:02 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2292 | 0 | 92% | 98% |
| 0.0 s after sending | 2292 | 0 | 96% | 99% |
| 0.1 s after sending | 2292 | 0 | 92% | 98% |
| 0.25 s after sending | 2292 | 0 | 92% | 98% |
| 0.5 s after sending | 2292 | 0 | 90% | 98% |
| 1.0 s after sending | 2292 | 0 | 85% | 95% |
| 2.0 s after sending | 2292 | 156 | 50% | 57% |
| 4.0 s after sending | 2292 | 101,988 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.9 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1938 windows, from a later HTTP look in 354.

Windows: cancelled 189, kept 2103, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1861 | 32 | 1821 (0) | $939.91 | $+474.29 | +50.5% | +7% to +97% |
| Main with 5 shares | 1861 | 32 | 1821 (0) | $94.25 | $+65.75 | +69.8% | +28% to +109% |
| Every window, real place in the queue | 2000 | 34 | 1954 (0) | $1008.41 | $+505.79 | +50.2% | +6% to +100% |
| Every window, always first (ideal, not reachable) | 2000 | 36 | 1956 (0) | $1011.03 | $+564.77 | +55.9% | +10% to +106% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
