# Range sets, four paper accounts of $500

No real orders. Last update 2026-12-26T02:11 UTC. Running since 2026-12-24T02:56, 1 full days finished. Hours with all prices: 41.8, without: 5.4.

A: set looks cheap. B: the same + first side 1c under the Binance fair price. C: random start + Binance rule. D: A + merging (Yes + No of the same market held in complete sets become $1 at once), added on 2026-12-24. Rules: sets_account.py, fixed on 2026-12-24.

| Account | Finished profit $ | Average full day $ (95% range) | Same days in the backtest $ | Sets started | Bought something | Full sets | Single sides (cost $) | Offer gone | Cash $ | Open sets |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **+3.81** | +2.36 | +9.35 (19 test days: +6.53) | 82 | 43 | 41 | 1 (-1.12) | 30 | 259.91 | 9 |
| B | **+1.52** | +0.19 | +8.91 (19 test days: +11.80) | 82 | 46 | 43 | 3 (-3.20) | 44 | 311.91 | 9 |
| C | **-6.10** | -5.74 | +9.50 (19 test days: +9.73) | 144 | 52 | 43 | 9 (-9.73) | 51 | 214.95 | 10 |
| D | **-27.29** | -8.25 | +9.35 (19 test days: +9.85) | 67 | 67 | 56 | 10 (-11.83) | 31 | 304.83 | 7 |

D merged $1002 in 60 merges. The test counts a merge as free; each cent of real cost would take $0.60 from D.

Decisions, fixed in advance: after 14 full days stop an account with zero or negative profit; after 45 full days an account passes when its whole 95% range is above zero. Now: 1 full days.

| Noon | A live | A backtest | B live | B backtest | C live | C backtest | D live | D backtest |
|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | +2.36 | +9.35 | +0.19 | +8.91 | -5.74 | +9.50 | -8.25 | +9.35 |
