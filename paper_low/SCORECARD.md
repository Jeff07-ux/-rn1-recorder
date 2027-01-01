# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 16:42 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2204 | 0 | 92% | 98% |
| 0.0 s after sending | 2204 | 0 | 96% | 99% |
| 0.1 s after sending | 2204 | 0 | 92% | 98% |
| 0.25 s after sending | 2204 | 0 | 92% | 98% |
| 0.5 s after sending | 2204 | 0 | 90% | 98% |
| 1.0 s after sending | 2204 | 0 | 85% | 95% |
| 2.0 s after sending | 2204 | 125 | 50% | 57% |
| 4.0 s after sending | 2204 | 102,090 | 2% | 2% |

Middle values: round trip 113 ms, order sent 22.5 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1864 windows, from a later HTTP look in 340.

Windows: cancelled 179, kept 2025, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1781 | 27 | 1746 (0) | $897.69 | $+294.29 | +32.8% | -22% to +89% |
| Main with 5 shares | 1781 | 27 | 1746 (0) | $90.00 | $+45.00 | +50.0% | -6% to +101% |
| Every window, real place in the queue | 1913 | 29 | 1872 (0) | $962.69 | $+329.29 | +34.2% | -22% to +91% |
| Every window, always first (ideal, not reachable) | 1913 | 30 | 1875 (0) | $964.81 | $+338.77 | +35.1% | -21% to +91% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
