# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $51.74 (pessimistic $24.24, optimistic $70.38).
- **Fill PnL** (marked to mid): $13.23 on 123 fills, $2,395 traded.
- **Net:** $64.97, pessimistic $37.47. That is about $154 per day (pessimistic $89).
- **Hours with a positive net:** 7 of 12.

- **Open inventory now:** $502.12 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $58.22, pessimistic $30.72. Inventory at liquidation $495.37 against $502.12 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +6.50% (pessimistic +3.75%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $51.74 (pessimistic $24.24, optimistic $70.38).
- **Fill PnL** (marked to mid): $13.23 on 123 fills, $2,395 traded.
- **Net:** $64.97, pessimistic $37.47. That is about $154 per day (pessimistic $89).
- **Hours with a positive net:** 7 of 12.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.45 | -3.87 | 2.58 | -0.54 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 21 | 8.26 | -6.55 | 1.71 | -1.42 | -0.88 | 277 |
| 20261221/00 | 8 | 17 | 7.56 | 41.08 | 48.64 | 43.97 | +0.45 | 179 |
| 20261221/01 | 9 | 25 | 6.47 | 8.21 | 14.68 | 10.84 | +0.10 | 323 |
| 20261221/02 | 8 | 9 | 2.54 | 10.96 | 13.50 | 11.88 | -0.64 | 330 |
| 20261221/03 | 9 | 1 | 2.77 | -0.59 | 2.18 | 0.65 | +1.00 | 403 |
| 20261221/04 | 8 | 5 | 2.55 | -3.68 | -1.13 | -2.48 | -4.25 | 340 |
| 20261221/04 | 9 | 3 | 1.48 | -0.78 | 0.69 | -0.13 | -0.49 | 395 |
| 20261221/05 | 9 | 9 | 5.22 | -7.91 | -2.69 | -5.53 | -1.34 | 444 |
| 20261221/06 | 8 | 18 | 3.75 | -10.09 | -6.33 | -8.39 | -4.29 | 516 |
| 20261221/07 | 8 | 5 | 2.63 | -8.93 | -6.31 | -7.75 | -3.92 | 502 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.54 | -11.11 | -9.57 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.09 | -10.33 | -9.24 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.40 | -6.77 | -4.37 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.14 | -1.89 | -1.75 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.63 | -2.55 | -0.92 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.04 | 0.00 | 0.04 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 1.80 | 0.00 | 1.80 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 5.80 | 6.49 | 12.29 |
| Will Spider-Man die in Avengers: Doomsday? | 9.97 | 63.49 | 73.46 |