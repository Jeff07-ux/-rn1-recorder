# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 14:12 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2174 | 0 | 92% | 98% |
| 0.0 s after sending | 2174 | 0 | 96% | 99% |
| 0.1 s after sending | 2174 | 0 | 92% | 98% |
| 0.25 s after sending | 2174 | 0 | 92% | 98% |
| 0.5 s after sending | 2174 | 0 | 90% | 98% |
| 1.0 s after sending | 2174 | 0 | 85% | 95% |
| 2.0 s after sending | 2174 | 104 | 50% | 57% |
| 4.0 s after sending | 2174 | 102,108 | 2% | 2% |

Middle values: round trip 114 ms, order sent 22.4 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1838 windows, from a later HTTP look in 336.

Windows: cancelled 176, kept 1998, missed 2.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1754 | 27 | 1719 (0) | $884.19 | $+307.79 | +34.8% | -20% to +89% |
| Main with 5 shares | 1754 | 27 | 1719 (0) | $88.65 | $+46.35 | +52.3% | -2% to +102% |
| Every window, real place in the queue | 1883 | 29 | 1842 (0) | $947.69 | $+344.29 | +36.3% | -20% to +92% |
| Every window, always first (ideal, not reachable) | 1883 | 30 | 1845 (0) | $949.81 | $+353.77 | +37.2% | -18% to +92% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
