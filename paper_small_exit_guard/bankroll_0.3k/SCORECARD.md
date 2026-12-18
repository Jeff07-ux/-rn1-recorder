# Paper trading: rewards bot, bankroll $300 (forward test)

Strategy: `paper_rw_1back_jump_small_exitguard`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $60, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $27.64 (pessimistic $12.68, optimistic $36.90).
- **Fill PnL** (marked to mid): $-21.77 on 244 fills, $1,887 traded.
- **Net:** $5.87, pessimistic $-9.09. That is about $28 per day (pessimistic $-43).
- **Hours with a positive net:** 3 of 6.

- **Open inventory now:** $131.60 across 9 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $300, fixed (profits not reinvested). Net since start = +1.96% (pessimistic -3.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $365 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $27.64 (pessimistic $12.68, optimistic $36.90).
- **Fill PnL** (marked to mid): $-21.77 on 244 fills, $1,887 traded.
- **Net:** $5.87, pessimistic $-9.09. That is about $28 per day (pessimistic $-43).
- **Hours with a positive net:** 3 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 12 | 27 | 2.54 | 7.19 | 9.73 | 8.18 | +1.38 | 92 |
| 20261218/01 | 6 | 7 | 2.38 | 1.15 | 3.54 | 2.17 | -0.33 | 111 |
| 20261218/02 | 9 | 13 | 1.67 | -6.13 | -4.46 | -5.38 | -1.14 | 162 |
| 20261218/02 | 8 | 55 | 5.01 | 7.14 | 12.15 | 9.71 | -0.48 | 32 |
| 20261218/03 | 14 | 72 | 8.37 | -15.23 | -6.87 | -11.39 | -0.47 | 101 |
| 20261218/04 | 11 | 70 | 7.67 | -15.89 | -8.22 | -12.39 | -2.20 | 132 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 17°C on December 18? | 1.06 | -6.21 | -5.15 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 0.58 | -4.56 | -3.99 |
| Will the highest temperature in Busan be 9°C on December 18? | 1.36 | -3.23 | -1.87 |
| Shipping targeted in Hormuz on December 18, 2026? | 1.01 | -1.80 | -0.79 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 2.81 | -3.60 | -0.79 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 1.33 | -1.95 | -0.62 |
| Will "The Murder of JonBenét Ramsey: Limited Series" be the top US Netflix show  | 0.02 | 0.00 | 0.02 |
| Will "Avengers: Doomsday" score at least 39 on the Rotten Tomatoes Tomatometer? | 0.04 | 0.00 | 0.04 |
| Will Yuji Kuroiwa win the 2027 Kanagawa gubernatorial election? | 0.21 | 0.00 | 0.21 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.39 | 0.00 | 0.39 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.51 | 0.00 | 0.51 |
| Will the highest temperature in Wellington be 20°C on December 18? | 0.80 | 0.00 | 0.80 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 1.51 | -0.40 | 1.11 |
| Will Spider-Man die in Avengers: Doomsday? | 7.00 | -3.63 | 3.37 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 1.79 | 1.99 | 3.78 |
| Will Loki die in Avengers: Doomsday? | 5.94 | 1.62 | 7.56 |