# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 17:16 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1349 | 0 | 92% | 98% |
| 0.0 s after sending | 1349 | 0 | 96% | 98% |
| 0.1 s after sending | 1349 | 0 | 92% | 98% |
| 0.25 s after sending | 1349 | 0 | 92% | 98% |
| 0.5 s after sending | 1349 | 0 | 91% | 97% |
| 1.0 s after sending | 1349 | 0 | 85% | 95% |
| 2.0 s after sending | 1349 | 887 | 45% | 51% |
| 4.0 s after sending | 1349 | 102,211 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1122 windows, from a later HTTP look in 227.

Windows: cancelled 104, kept 1245.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 968 | 20 | 946 (0) | $491.87 | $+468.15 | +95.2% | after 5 days |
| Main with 5 shares | 968 | 20 | 946 (0) | $49.30 | $+50.70 | +102.8% | after 5 days |
| Every window, real place in the queue | 1056 | 22 | 1028 (0) | $534.87 | $+525.15 | +98.2% | after 5 days |
| Every window, always first (ideal, not reachable) | 1056 | 23 | 1031 (0) | $536.99 | $+534.63 | +99.6% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
