# Range sets, four paper accounts of $500

No real orders. Last update 2026-12-26T10:33 UTC. Running since 2026-12-24T02:56, 1 full days finished. Hours with all prices: 50.2, without: 5.5.

A: set looks cheap. B: the same + first side 1c under the Binance fair price. C: random start + Binance rule. D: A + merging (Yes + No of the same market held in complete sets become $1 at once), added on 2026-12-24. Rules: sets_account.py, fixed on 2026-12-24.

| Account | Finished profit $ | Average full day $ (95% range) | Same days in the backtest $ | Sets started | Bought something | Full sets | Single sides (cost $) | Offer gone | Cash $ | Open sets |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **-3.99** | +2.36 | +9.35 (19 test days: +6.53) | 92 | 53 | 50 | 3 (-8.92) | 39 | 0.19 | 17 |
| B | **-0.03** | +0.19 | +8.91 (19 test days: +11.80) | 92 | 56 | 51 | 5 (-4.75) | 60 | 39.23 | 17 |
| C | **-7.98** | -5.74 | +9.50 (19 test days: +9.73) | 175 | 62 | 51 | 11 (-11.61) | 85 | 0.77 | 18 |
| D | **-31.77** | -8.25 | +9.35 (19 test days: +9.85) | 77 | 77 | 65 | 12 (-19.64) | 39 | 134.16 | 12 |

D merged $1104 in 67 merges. The test counts a merge as free; each cent of real cost would take $0.67 from D.

Decisions, fixed in advance: after 14 full days stop an account with zero or negative profit; after 45 full days an account passes when its whole 95% range is above zero. Now: 1 full days.

| Noon | A live | A backtest | B live | B backtest | C live | C backtest | D live | D backtest |
|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | +2.36 | +9.35 | +0.19 | +8.91 | -5.74 | +9.50 | -8.25 | +9.35 |
