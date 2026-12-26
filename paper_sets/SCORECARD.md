# Range sets, four paper accounts of $500

No real orders. Last update 2026-12-26T17:59 UTC. Running since 2026-12-24T02:56, 1 full days finished. Hours with all prices: 56.5, without: 6.5.

A: set looks cheap. B: the same + first side 1c under the Binance fair price. C: random start + Binance rule. D: A + merging (Yes + No of the same market held in complete sets become $1 at once), added on 2026-12-24. Rules: sets_account.py, fixed on 2026-12-24.

| Account | Finished profit $ | Average full day $ (95% range) | Same days in the backtest $ | Sets started | Bought something | Full sets | Single sides (cost $) | Offer gone | Cash $ | Open sets |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **-1.81** | +2.36 | +9.35 (19 test days: +6.53) | 96 | 53 | 50 | 3 (-8.92) | 39 | 498.19 | 0 |
| B | **+1.35** | +0.19 | +8.91 (19 test days: +11.80) | 96 | 59 | 54 | 5 (-4.75) | 66 | 501.35 | 0 |
| C | **-6.23** | -5.74 | +9.50 (19 test days: +9.73) | 186 | 63 | 52 | 11 (-11.61) | 85 | 473.84 | 1 |
| D | **-31.55** | -8.25 | +9.35 (19 test days: +9.85) | 81 | 81 | 69 | 12 (-19.64) | 42 | 468.45 | 0 |

D merged $1104 in 67 merges. The test counts a merge as free; each cent of real cost would take $0.67 from D.

Decisions, fixed in advance: after 14 full days stop an account with zero or negative profit; after 45 full days an account passes when its whole 95% range is above zero. Now: 1 full days.

| Noon | A live | A backtest | B live | B backtest | C live | C backtest | D live | D backtest |
|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | +2.36 | +9.35 | +0.19 | +8.91 | -5.74 | +9.50 | -8.25 | +9.35 |
