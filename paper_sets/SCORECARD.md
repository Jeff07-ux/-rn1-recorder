# Range sets, four paper accounts of $500

No real orders. Last update 2026-12-30T22:54 UTC. Running since 2026-12-24T02:56, 6 full days finished. Hours with all prices: 149.2, without: 14.8.

A: set looks cheap. B: the same + first side 1c under the Binance fair price. C: random start + Binance rule. D: A + merging (Yes + No of the same market held in complete sets become $1 at once), added on 2026-12-24. Rules: sets_account.py, fixed on 2026-12-24.

**C and D were stopped on 2026-12-28 at the owner's request.** They start no new sets; sets already bought run to their payout. Do not use their daily averages, or comparisons with them, after 2026-12-28.

| Account | Finished profit $ | Average full day $ (95% range) | Same days in the backtest $ | Sets started | Bought something | Full sets | Single sides (cost $) | Offer gone | Cash $ | Open sets |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **-2.55** | -0.85 (-3.80 to +1.90) | +11.25 (19 test days: +6.53) | 253 | 138 | 127 | 9 (-17.55) | 73 | 168.82 | 12 |
| B | **-9.34** | -1.97 (-4.36 to +0.29) | +14.07 (19 test days: +11.80) | 253 | 145 | 133 | 11 (-24.47) | 144 | 222.71 | 11 |
| C | **-20.31** | -3.32 (-6.39 to -0.82) | +11.35 (19 test days: +9.73) | 280 | 107 | 86 | 21 (-30.79) | 131 | 479.69 | 0 |
| D | **-26.11** | -1.53 (-5.06 to +1.70) | +11.00 (19 test days: +9.85) | 161 | 161 | 146 | 15 (-32.67) | 76 | 473.89 | 0 |

D merged $2915 in 171 merges. The test counts a merge as free; each cent of real cost would take $1.71 from D.

- Does the Binance filter help? B minus A: -1.11 a day (-4.65 to +2.21), 6 days
- Does the gap matter? B minus C: +1.36 a day (-1.01 to +3.51), 6 days
- Does merging help? D minus A: -0.68 a day (-5.20 to +2.70), 6 days

Decisions, fixed in advance: after 14 full days stop an account with zero or negative profit; after 45 full days an account passes when its whole 95% range is above zero. Now: 6 full days.

| Noon | A live | A backtest | B live | B backtest | C live | C backtest | D live | D backtest |
|---|---|---|---|---|---|---|---|---|
| 2026-12-30 | -5.17 | +9.86 | -3.23 | +13.66 | +0.00 | +5.02 | +0.00 | +9.86 |
| 2026-12-29 | +2.29 | +7.47 | +2.16 | +13.08 | +0.00 | +14.17 | +0.00 | +7.47 |
| 2026-12-28 | +1.31 | +4.30 | -7.12 | +6.35 | -9.27 | +14.68 | +2.04 | +4.30 |
| 2026-12-27 | +0.84 | +29.86 | -2.51 | +36.75 | -4.81 | +16.44 | +3.41 | +28.36 |
| 2026-12-26 | -6.74 | +6.66 | -1.28 | +5.67 | -0.13 | +8.30 | -6.38 | +6.66 |
| 2026-12-25 | +2.36 | +9.35 | +0.19 | +8.91 | -5.74 | +9.50 | -8.25 | +9.35 |
