# Range sets, four paper accounts of $500

No real orders. Last update 2026-12-25T22:11 UTC. Running since 2026-12-24T02:56, 1 full days finished. Hours with all prices: 37.8, without: 5.4.

A: set looks cheap. B: the same + first side 1c under the Binance fair price. C: random start + Binance rule. D: A + merging (Yes + No of the same market held in complete sets become $1 at once), added on 2026-12-24. Rules: sets_account.py, fixed on 2026-12-24.

| Account | Finished profit $ | Average full day $ (95% range) | Same days in the backtest $ | Sets started | Bought something | Full sets | Single sides (cost $) | Offer gone | Cash $ | Open sets |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **+4.92** | +2.36 | +9.35 (19 test days: +6.53) | 77 | 38 | 36 | 0 (+0.00) | 24 | 370.09 | 5 |
| B | **+2.64** | +0.19 | +8.91 (19 test days: +11.80) | 77 | 41 | 37 | 2 (-2.08) | 37 | 395.63 | 5 |
| C | **-6.10** | -5.74 | +9.50 (19 test days: +9.73) | 143 | 50 | 41 | 9 (-9.73) | 50 | 224.91 | 8 |
| D | **-25.17** | -8.25 | +9.35 (19 test days: +9.85) | 62 | 62 | 51 | 9 (-10.72) | 25 | 360.00 | 5 |

D merged $947 in 53 merges. The test counts a merge as free; each cent of real cost would take $0.53 from D.

Decisions, fixed in advance: after 14 full days stop an account with zero or negative profit; after 45 full days an account passes when its whole 95% range is above zero. Now: 1 full days.

| Noon | A live | A backtest | B live | B backtest | C live | C backtest | D live | D backtest |
|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | +2.36 | +9.35 | +0.19 | +8.91 | -5.74 | +9.50 | -8.25 | +9.35 |
