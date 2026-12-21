# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $24.66 (pessimistic $12.56, optimistic $33.80).
- **Fill PnL** (marked to mid): $41.28 on 70 fills, $1,554 traded.
- **Net:** $65.95, pessimistic $53.84. That is about $194 per day (pessimistic $158).
- **Hours with a positive net:** 4 of 10.

- **Open inventory now:** $300.71 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $59.40, pessimistic $47.29. Inventory at liquidation $294.16 against $300.71 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +13.19% (pessimistic +10.77%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $24.66 (pessimistic $12.56, optimistic $33.80).
- **Fill PnL** (marked to mid): $41.28 on 70 fills, $1,554 traded.
- **Net:** $65.95, pessimistic $53.84. That is about $194 per day (pessimistic $158).
- **Hours with a positive net:** 4 of 10.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.38 | -4.36 | -3.98 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.90 | -5.04 | -0.14 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.96 | 0.00 | 0.96 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.29 | 0.69 | 0.98 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.34 | 0.97 | 1.31 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.96 | 0.00 | 0.96 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.29 | 0.69 | 0.98 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.34 | 0.97 | 1.31 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 2.31 | 3.07 | 5.37 |
| Will Spider-Man die in Avengers: Doomsday? | 10.08 | 47.83 | 57.91 |