# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 26 Dec 2026 04:01 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (94% of windows). Money: wait for 14 settled days, now 1.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 326 | 0 | 94% | 98% |
| 0.0 s after sending | 326 | 0 | 97% | 98% |
| 0.1 s after sending | 326 | 0 | 94% | 98% |
| 0.25 s after sending | 326 | 0 | 94% | 98% |
| 0.5 s after sending | 326 | 0 | 93% | 98% |
| 1.0 s after sending | 326 | 0 | 87% | 95% |
| 2.0 s after sending | 326 | 857 | 46% | 52% |
| 4.0 s after sending | 326 | 102,130 | 2% | 2% |

Middle values: round trip 101 ms, order sent 19.0 s after the 5-minute mark, our clock is 6 ms behind the exchange (corrected).
Queue read from the live book in 286 windows, from a later HTTP look in 40.

Windows: cancelled 18, kept 308.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 31 | 1 | 30 (0) | $16.00 | $+34.00 | +212.5% | after 5 days |
| Main with 5 shares | 31 | 1 | 30 (0) | $1.60 | $+3.40 | +212.5% | after 5 days |
| Every window, real place in the queue | 33 | 1 | 32 (0) | $17.00 | $+33.00 | +194.1% | after 5 days |
| Every window, always first (ideal, not reachable) | 33 | 1 | 32 (0) | $17.00 | $+33.00 | +194.1% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
