# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 21 (18.2 h of data).
- **Reward:** $36.05 (pessimistic $15.38, optimistic $52.20).
- **Fill PnL** (marked to mid): $-100.81 on 126 fills, $2,490 traded.
- **Net:** $-64.76, pessimistic $-85.43. That is about $-85 per day (pessimistic $-112).
- **Hours with a positive net:** 5 of 21.

- **Open inventory now:** $217.73 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-70.43, pessimistic $-91.10. Inventory at liquidation $212.06 against $217.73 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -12.95% (pessimistic -17.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 21 (18.2 h of data).
- **Reward:** $36.05 (pessimistic $15.38, optimistic $52.20).
- **Fill PnL** (marked to mid): $-100.81 on 126 fills, $2,490 traded.
- **Net:** $-64.76, pessimistic $-85.43. That is about $-85 per day (pessimistic $-112).
- **Hours with a positive net:** 5 of 21.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.52 | 8.41 | 12.93 | 10.48 | -0.34 | 102 |
| 20261221/01 | 3 | 21 | 2.49 | -27.84 | -25.35 | -26.68 | +0.44 | 167 |
| 20261221/02 | 3 | 6 | 0.99 | 9.62 | 10.60 | 9.97 | -0.33 | 199 |
| 20261221/03 | 3 | 3 | 0.69 | -3.38 | -2.69 | -3.10 | +0.75 | 322 |
| 20261221/04 | 3 | 7 | 0.35 | -4.71 | -4.37 | -4.56 | -0.88 | 197 |
| 20261221/04 | 4 | 3 | 0.77 | -1.61 | -0.84 | -1.29 | -0.49 | 252 |
| 20261221/05 | 3 | 8 | 2.26 | -4.66 | -2.40 | -3.62 | -1.48 | 217 |
| 20261221/06 | 3 | 2 | 1.32 | -9.33 | -8.01 | -8.80 | -11.00 | 253 |
| 20261221/07 | 4 | 8 | 2.28 | -7.10 | -4.82 | -6.04 | -3.41 | 256 |
| 20261221/08 | 4 | 10 | 2.23 | -6.15 | -3.92 | -5.07 | -4.10 | 339 |
| 20261221/09 | 2 | 3 | 1.04 | -4.30 | -3.26 | -3.86 | -0.50 | 279 |
| 20261221/10 | 3 | 0 | 0.06 | -0.36 | -0.30 | -0.33 | +nan | 279 |
| 20261221/10 | 4 | 0 | 0.60 | -4.29 | -3.69 | -4.07 | +nan | 275 |
| 20261221/11 | 2 | 2 | 0.36 | 0.84 | 1.19 | 0.98 | -0.00 | 122 |
| 20261221/12 | 3 | 3 | 0.66 | 1.44 | 2.10 | 1.66 | -0.50 | 104 |
| 20261221/13 | 3 | 9 | 2.44 | -17.11 | -14.67 | -16.14 | -2.52 | 216 |
| 20261221/14 | 4 | 8 | 3.13 | 2.01 | 5.14 | 3.22 | -3.17 | 251 |
| 20261221/15 | 4 | 3 | 1.97 | -3.42 | -1.45 | -2.60 | +0.58 | 264 |
| 20261221/15 | 5 | 0 | 1.55 | -2.84 | -1.29 | -2.26 | +nan | 261 |
| 20261221/16 | 5 | 16 | 2.33 | -10.86 | -8.53 | -9.82 | -1.79 | 189 |
| 20261221/17 | 6 | 2 | 4.00 | -15.16 | -11.16 | -13.52 | -20.83 | 218 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.34 | -16.92 | -13.58 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.54 | -11.80 | -9.26 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -12.76 | -7.21 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.04 | -10.75 | -6.71 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 3.04 | -9.07 | -6.03 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will India’s Unemployment Rate increase in December? | 1.58 | -3.35 | -1.77 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 0.14 | 0.00 | 0.14 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.15 | 0.00 | 0.15 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.17 | 0.00 | 0.17 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.63 | 0.00 | 0.63 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.16 | 0.00 | 1.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.56 | 0.00 | 1.56 |
| Will Spider-Man die in Avengers: Doomsday? | 4.94 | 0.55 | 5.49 |