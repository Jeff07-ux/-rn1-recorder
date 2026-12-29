# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 15:46 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1331 | 0 | 92% | 98% |
| 0.0 s after sending | 1331 | 0 | 96% | 98% |
| 0.1 s after sending | 1331 | 0 | 92% | 98% |
| 0.25 s after sending | 1331 | 0 | 92% | 98% |
| 0.5 s after sending | 1331 | 0 | 91% | 97% |
| 1.0 s after sending | 1331 | 0 | 85% | 95% |
| 2.0 s after sending | 1331 | 950 | 45% | 51% |
| 4.0 s after sending | 1331 | 102,206 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1106 windows, from a later HTTP look in 225.

Windows: cancelled 103, kept 1228.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 951 | 19 | 930 (0) | $482.87 | $+427.15 | +88.5% | after 5 days |
| Main with 5 shares | 951 | 19 | 930 (0) | $48.40 | $+46.60 | +96.3% | after 5 days |
| Every window, real place in the queue | 1038 | 21 | 1011 (0) | $525.37 | $+484.65 | +92.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 1038 | 22 | 1014 (0) | $527.49 | $+494.13 | +93.7% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
