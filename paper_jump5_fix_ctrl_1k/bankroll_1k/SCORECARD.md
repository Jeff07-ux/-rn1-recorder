# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 16 (13.2 h of data).
- **Reward:** $68.94 (pessimistic $32.72, optimistic $93.35).
- **Fill PnL** (marked to mid): $7.51 on 176 fills, $3,144 traded.
- **Net:** $76.45, pessimistic $40.24. That is about $139 per day (pessimistic $73).
- **Hours with a positive net:** 10 of 16.

- **Open inventory now:** $604.41 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $50.29, pessimistic $14.08. Inventory at liquidation $578.25 against $604.41 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.65% (pessimistic +4.02%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 16 (13.2 h of data).
- **Reward:** $68.94 (pessimistic $32.72, optimistic $93.35).
- **Fill PnL** (marked to mid): $7.51 on 176 fills, $3,144 traded.
- **Net:** $76.45, pessimistic $40.24. That is about $139 per day (pessimistic $73).
- **Hours with a positive net:** 10 of 16.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.49 | -3.87 | 2.62 | -0.52 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 24 | 8.37 | -4.15 | 4.23 | 1.05 | -1.18 | 301 |
| 20261221/00 | 8 | 17 | 8.42 | 44.20 | 52.62 | 47.72 | +0.45 | 208 |
| 20261221/01 | 8 | 31 | 5.76 | 8.21 | 13.98 | 10.66 | +0.33 | 241 |
| 20261221/02 | 9 | 9 | 3.04 | 4.88 | 7.93 | 5.98 | -0.64 | 207 |
| 20261221/03 | 10 | 1 | 3.14 | 4.14 | 7.28 | 5.54 | +1.00 | 271 |
| 20261221/04 | 10 | 6 | 3.49 | -11.39 | -7.90 | -9.73 | -4.67 | 243 |
| 20261221/04 | 10 | 3 | 1.78 | 0.89 | 2.67 | 1.67 | -0.49 | 300 |
| 20261221/05 | 10 | 17 | 5.90 | -13.20 | -7.30 | -10.53 | -1.91 | 350 |
| 20261221/06 | 9 | 21 | 4.23 | -5.20 | -0.97 | -3.24 | -3.80 | 434 |
| 20261221/07 | 8 | 8 | 2.98 | -6.13 | -3.15 | -4.75 | -3.41 | 447 |
| 20261221/08 | 10 | 14 | 4.91 | -3.38 | 1.53 | -0.91 | -3.21 | 569 |
| 20261221/09 | 9 | 4 | 4.87 | -0.95 | 3.92 | 1.33 | +0.66 | 543 |
| 20261221/10 | 6 | 0 | 0.33 | -0.73 | -0.40 | -0.60 | +nan | 542 |
| 20261221/10 | 9 | 11 | 3.15 | -1.19 | 1.96 | 0.17 | -1.27 | 604 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.39 | -14.74 | -10.36 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.42 | -7.72 | -4.30 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.37 | -4.55 | -4.18 |
| Will Microsoft acquire or acquihire an AI lab before 2028? | 0.28 | -2.70 | -2.42 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 3.53 | -4.73 | -1.20 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.63 | -5.04 | -0.41 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 1.80 | 0.00 | 1.80 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.04 | 0.40 | 2.44 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.63 | 2.31 | 3.95 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 8.20 | 9.33 | 17.53 |
| Will Spider-Man die in Avengers: Doomsday? | 11.37 | 46.05 | 57.42 |