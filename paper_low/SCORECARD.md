# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 28 Dec 2026 02:52 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (91% of windows). Money: wait for 14 settled days, now 3.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 888 | 0 | 91% | 97% |
| 0.0 s after sending | 888 | 0 | 95% | 97% |
| 0.1 s after sending | 888 | 0 | 91% | 97% |
| 0.25 s after sending | 888 | 0 | 91% | 97% |
| 0.5 s after sending | 888 | 0 | 90% | 96% |
| 1.0 s after sending | 888 | 0 | 84% | 94% |
| 2.0 s after sending | 888 | 1,063 | 43% | 49% |
| 4.0 s after sending | 888 | 102,228 | 2% | 3% |

Middle values: round trip 114 ms, order sent 20.0 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 738 windows, from a later HTTP look in 150.

Windows: cancelled 77, kept 811.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 549 | 12 | 536 (0) | $279.30 | $+280.72 | +100.5% | after 5 days |
| Main with 5 shares | 549 | 12 | 536 (0) | $28.00 | $+32.00 | +114.3% | after 5 days |
| Every window, real place in the queue | 595 | 14 | 577 (0) | $301.80 | $+358.22 | +118.7% | after 5 days |
| Every window, always first (ideal, not reachable) | 595 | 14 | 580 (0) | $303.30 | $+356.72 | +117.6% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
