# Range sets, four paper accounts of $500

No real orders. Last update 2026-12-30T09:32 UTC. Running since 2026-12-24T02:56, 5 full days finished. Hours with all prices: 137.7, without: 12.8.

A: set looks cheap. B: the same + first side 1c under the Binance fair price. C: random start + Binance rule. D: A + merging (Yes + No of the same market held in complete sets become $1 at once), added on 2026-12-24. Rules: sets_account.py, fixed on 2026-12-24.

**C and D were stopped on 2026-12-28 at the owner's request.** They start no new sets; sets already bought run to their payout. Do not use their daily averages, or comparisons with them, after 2026-12-28.

| Account | Finished profit $ | Average full day $ (95% range) | Same days in the backtest $ | Sets started | Bought something | Full sets | Single sides (cost $) | Offer gone | Cash $ | Open sets |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **+2.62** | +0.01 (-3.42 to +2.12) | +11.53 (19 test days: +6.53) | 228 | 121 | 113 | 5 (-12.47) | 64 | 106.20 | 18 |
| B | **-9.25** | -1.71 (-4.74 to +0.83) | +14.15 (19 test days: +11.80) | 228 | 127 | 116 | 10 (-21.99) | 129 | 179.66 | 13 |
| C | **-20.31** | -3.99 (-6.97 to -1.01) | +12.62 (19 test days: +9.73) | 280 | 107 | 86 | 21 (-30.79) | 131 | 479.69 | 0 |
| D | **-26.11** | -1.84 (-5.85 to +2.18) | +11.23 (19 test days: +9.85) | 161 | 161 | 146 | 15 (-32.67) | 76 | 473.89 | 0 |

D merged $2915 in 171 merges. The test counts a merge as free; each cent of real cost would take $1.71 from D.

- Does the Binance filter help? B minus A: -1.72 a day (-5.75 to +2.17), 5 days
- Does the gap matter? B minus C: +2.28 a day (+0.20 to +4.42), 5 days
- Does merging help? D minus A: -1.85 a day (-6.31 to +1.39), 5 days

Decisions, fixed in advance: after 14 full days stop an account with zero or negative profit; after 45 full days an account passes when its whole 95% range is above zero. Now: 5 full days.

| Noon | A live | A backtest | B live | B backtest | C live | C backtest | D live | D backtest |
|---|---|---|---|---|---|---|---|---|
| 2026-12-29 | +2.29 | +7.47 | +2.16 | +13.08 | +0.00 | +14.17 | +0.00 | +7.47 |
| 2026-12-28 | +1.31 | +4.30 | -7.12 | +6.35 | -9.27 | +14.68 | +2.04 | +4.30 |
| 2026-12-27 | +0.84 | +29.86 | -2.51 | +36.75 | -4.81 | +16.44 | +3.41 | +28.36 |
| 2026-12-26 | -6.74 | +6.66 | -1.28 | +5.67 | -0.13 | +8.30 | -6.38 | +6.66 |
| 2026-12-25 | +2.36 | +9.35 | +0.19 | +8.91 | -5.74 | +9.50 | -8.25 | +9.35 |
