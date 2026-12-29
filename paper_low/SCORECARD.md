# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 09:51 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1260 | 0 | 92% | 98% |
| 0.0 s after sending | 1260 | 0 | 96% | 98% |
| 0.1 s after sending | 1260 | 0 | 92% | 98% |
| 0.25 s after sending | 1260 | 0 | 92% | 98% |
| 0.5 s after sending | 1260 | 0 | 91% | 97% |
| 1.0 s after sending | 1260 | 0 | 85% | 94% |
| 2.0 s after sending | 1260 | 988 | 44% | 50% |
| 4.0 s after sending | 1260 | 102,211 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.2 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1042 windows, from a later HTTP look in 218.

Windows: cancelled 100, kept 1160.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 885 | 19 | 864 (0) | $450.30 | $+459.72 | +102.1% | after 5 days |
| Main with 5 shares | 885 | 19 | 864 (0) | $45.10 | $+49.90 | +110.6% | after 5 days |
| Every window, real place in the queue | 967 | 21 | 940 (0) | $490.30 | $+519.72 | +106.0% | after 5 days |
| Every window, always first (ideal, not reachable) | 967 | 22 | 943 (0) | $492.42 | $+529.20 | +107.5% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
