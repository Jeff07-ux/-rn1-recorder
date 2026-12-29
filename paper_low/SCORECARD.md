# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 03:26 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1183 | 0 | 92% | 97% |
| 0.0 s after sending | 1183 | 0 | 96% | 98% |
| 0.1 s after sending | 1183 | 0 | 92% | 97% |
| 0.25 s after sending | 1183 | 0 | 92% | 97% |
| 0.5 s after sending | 1183 | 0 | 91% | 97% |
| 1.0 s after sending | 1183 | 0 | 85% | 95% |
| 2.0 s after sending | 1183 | 968 | 44% | 50% |
| 4.0 s after sending | 1183 | 102,219 | 3% | 3% |

Middle values: round trip 109 ms, order sent 20.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 981 windows, from a later HTTP look in 202.

Windows: cancelled 94, kept 1089.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 813 | 17 | 794 (0) | $413.30 | $+396.72 | +96.0% | after 5 days |
| Main with 5 shares | 813 | 17 | 794 (0) | $41.40 | $+43.60 | +105.3% | after 5 days |
| Every window, real place in the queue | 890 | 19 | 865 (0) | $450.80 | $+459.22 | +101.9% | after 5 days |
| Every window, always first (ideal, not reachable) | 890 | 20 | 868 (0) | $452.92 | $+468.70 | +103.5% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
