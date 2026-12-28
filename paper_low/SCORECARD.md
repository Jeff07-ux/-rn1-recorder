# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 28 Dec 2026 11:11 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (91% of windows). Money: wait for 14 settled days, now 3.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 988 | 0 | 91% | 97% |
| 0.0 s after sending | 988 | 0 | 95% | 97% |
| 0.1 s after sending | 988 | 0 | 91% | 97% |
| 0.25 s after sending | 988 | 0 | 91% | 97% |
| 0.5 s after sending | 988 | 0 | 90% | 97% |
| 1.0 s after sending | 988 | 0 | 85% | 94% |
| 2.0 s after sending | 988 | 967 | 44% | 50% |
| 4.0 s after sending | 988 | 102,224 | 2% | 3% |

Middle values: round trip 112 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 817 windows, from a later HTTP look in 171.

Windows: cancelled 85, kept 903.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 639 | 14 | 624 (0) | $325.30 | $+334.72 | +102.9% | after 5 days |
| Main with 5 shares | 639 | 14 | 624 (0) | $32.60 | $+37.40 | +114.7% | after 5 days |
| Every window, real place in the queue | 695 | 16 | 674 (0) | $352.30 | $+407.72 | +115.7% | after 5 days |
| Every window, always first (ideal, not reachable) | 695 | 16 | 678 (0) | $354.30 | $+405.72 | +114.5% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
