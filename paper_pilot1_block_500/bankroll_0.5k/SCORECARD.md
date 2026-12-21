# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 20 (17.2 h of data).
- **Reward:** $35.67 (pessimistic $17.27, optimistic $50.33).
- **Fill PnL** (marked to mid): $19.80 on 108 fills, $2,314 traded.
- **Net:** $55.47, pessimistic $37.07. That is about $77 per day (pessimistic $52).
- **Hours with a positive net:** 9 of 20.

- **Open inventory now:** $144.26 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $52.42, pessimistic $34.02. Inventory at liquidation $141.21 against $144.26 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +11.09% (pessimistic +7.41%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 20 (17.2 h of data).
- **Reward:** $35.67 (pessimistic $17.27, optimistic $50.33).
- **Fill PnL** (marked to mid): $19.80 on 108 fills, $2,314 traded.
- **Net:** $55.47, pessimistic $37.07. That is about $77 per day (pessimistic $52).
- **Hours with a positive net:** 9 of 20.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 6 | 4.73 | 0.97 | 5.70 | 3.22 | +0.50 | 107 |
| 20261220/22 | 4 | 6 | 3.96 | -14.00 | -10.05 | -11.98 | +1.08 | 109 |
| 20261220/23 | 3 | 1 | 1.03 | -4.01 | -2.97 | -3.49 | -1.50 | 107 |
| 20261220/23 | 4 | 5 | 5.65 | -12.42 | -6.78 | -8.61 | -6.21 | 196 |
| 20261221/00 | 4 | 12 | 3.47 | 64.19 | 67.66 | 65.64 | -0.34 | 124 |
| 20261221/01 | 4 | 22 | 2.80 | 4.54 | 7.34 | 5.86 | +0.39 | 212 |
| 20261221/02 | 3 | 6 | 0.94 | 13.68 | 14.62 | 14.02 | -0.33 | 249 |
| 20261221/03 | 4 | 2 | 0.73 | -7.53 | -6.80 | -7.25 | +0.50 | 293 |
| 20261221/04 | 5 | 6 | 0.59 | -2.22 | -1.63 | -1.98 | -0.91 | 197 |
| 20261221/04 | 6 | 4 | 0.77 | -1.92 | -1.15 | -1.59 | +0.59 | 301 |
| 20261221/05 | 3 | 8 | 1.35 | -1.19 | 0.16 | -0.61 | -1.48 | 346 |
| 20261221/06 | 3 | 0 | 0.73 | 3.85 | 4.59 | 4.12 | +nan | 350 |
| 20261221/07 | 4 | 6 | 1.71 | -2.56 | -0.85 | -1.81 | -3.48 | 404 |
| 20261221/08 | 5 | 1 | 1.23 | -5.32 | -4.09 | -4.78 | -0.50 | 395 |
| 20261221/09 | 4 | 3 | 1.40 | -2.44 | -1.04 | -1.80 | -0.50 | 337 |
| 20261221/10 | 3 | 0 | 0.12 | 0.00 | 0.12 | 0.06 | +nan | 337 |
| 20261221/10 | 4 | 0 | 0.68 | -7.52 | -6.84 | -7.21 | +nan | 329 |
| 20261221/11 | 3 | 4 | 0.25 | 0.33 | 0.58 | 0.43 | -0.32 | 138 |
| 20261221/12 | 5 | 3 | 1.41 | 3.93 | 5.33 | 4.52 | -0.50 | 143 |
| 20261221/13 | 4 | 13 | 2.13 | -10.57 | -8.43 | -9.71 | -1.92 | 144 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.24 | -6.84 | -5.60 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.65 | -9.00 | -5.35 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.75 | -4.36 | -3.60 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.00 | -4.03 | -3.03 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.90 | -5.04 | -0.14 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.96 | 0.00 | 0.96 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.29 | 0.69 | 0.98 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.30 | 0.23 | 2.53 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 3.48 | 5.11 | 8.60 |
| Will Spider-Man die in Avengers: Doomsday? | 11.68 | 46.51 | 58.18 |