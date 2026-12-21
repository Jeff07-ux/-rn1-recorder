# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $45.36 (pessimistic $21.36, optimistic $60.65).
- **Fill PnL** (marked to mid): $32.25 on 100 fills, $1,995 traded.
- **Net:** $77.61, pessimistic $53.61. That is about $228 per day (pessimistic $158).
- **Hours with a positive net:** 7 of 10.

- **Open inventory now:** $443.64 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $52.38, pessimistic $28.38. Inventory at liquidation $418.41 against $443.64 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.76% (pessimistic +5.36%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $45.36 (pessimistic $21.36, optimistic $60.65).
- **Fill PnL** (marked to mid): $32.25 on 100 fills, $1,995 traded.
- **Net:** $77.61, pessimistic $53.61. That is about $228 per day (pessimistic $158).
- **Hours with a positive net:** 7 of 10.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.20 | -10.00 | -8.80 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.14 | -1.89 | -1.75 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.46 | -1.95 | -0.49 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.04 | 0.00 | 0.04 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.12 | 0.00 | 0.12 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 1.60 | 0.00 | 1.60 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.47 | 0.65 | 2.12 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 4.73 | 6.22 | 10.95 |
| Will Spider-Man die in Avengers: Doomsday? | 9.22 | 62.32 | 71.53 |