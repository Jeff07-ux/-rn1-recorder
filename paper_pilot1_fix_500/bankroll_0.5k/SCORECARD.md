# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 19 (16.3 h of data).
- **Reward:** $45.82 (pessimistic $22.47, optimistic $64.02).
- **Fill PnL** (marked to mid): $12.65 on 110 fills, $2,304 traded.
- **Net:** $58.48, pessimistic $35.13. That is about $86 per day (pessimistic $52).
- **Hours with a positive net:** 11 of 19.

- **Open inventory now:** $270.51 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $53.06, pessimistic $29.71. Inventory at liquidation $265.09 against $270.51 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +11.70% (pessimistic +7.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 19 (16.3 h of data).
- **Reward:** $45.82 (pessimistic $22.47, optimistic $64.02).
- **Fill PnL** (marked to mid): $12.65 on 110 fills, $2,304 traded.
- **Net:** $58.48, pessimistic $35.13. That is about $86 per day (pessimistic $52).
- **Hours with a positive net:** 11 of 19.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 5 | 3 | 3.67 | -0.19 | 3.49 | 1.49 | +0.74 | 19 |
| 20261220/13 | 4 | 8 | 1.86 | 3.25 | 5.11 | 3.98 | -1.82 | 85 |
| 20261220/17 | 4 | 0 | 0.35 | 0.00 | 0.35 | 0.16 | +nan | 85 |
| 20261220/18 | 4 | 4 | 3.43 | -3.91 | -0.49 | -1.89 | -1.78 | 2 |
| 20261220/19 | 4 | 1 | 2.39 | -2.19 | 0.20 | -1.21 | -2.00 | 34 |
| 20261220/20 | 4 | 5 | 4.47 | 5.40 | 9.87 | 7.45 | +0.50 | 57 |
| 20261220/21 | 4 | 1 | 4.35 | 0.10 | 4.45 | 2.20 | +0.50 | 104 |
| 20261220/22 | 3 | 5 | 3.19 | -12.63 | -9.44 | -10.95 | +1.08 | 106 |
| 20261220/23 | 4 | 1 | 1.19 | -3.86 | -2.67 | -3.28 | -1.50 | 104 |
| 20261220/23 | 5 | 5 | 5.91 | -12.36 | -6.45 | -8.43 | -6.21 | 193 |
| 20261221/00 | 4 | 12 | 3.40 | 60.12 | 63.52 | 61.58 | -0.34 | 117 |
| 20261221/01 | 4 | 22 | 2.59 | 3.63 | 6.22 | 4.85 | +0.39 | 204 |
| 20261221/02 | 3 | 6 | 0.89 | 14.49 | 15.37 | 14.82 | -0.33 | 242 |
| 20261221/03 | 4 | 2 | 0.73 | -7.39 | -6.65 | -7.09 | +0.50 | 286 |
| 20261221/04 | 5 | 6 | 0.57 | -2.30 | -1.73 | -2.07 | -0.91 | 190 |
| 20261221/04 | 6 | 4 | 0.77 | -1.90 | -1.13 | -1.57 | +0.59 | 294 |
| 20261221/05 | 5 | 14 | 1.94 | 0.45 | 2.38 | 1.31 | -1.83 | 188 |
| 20261221/06 | 5 | 3 | 1.75 | -25.88 | -24.13 | -25.17 | -8.24 | 261 |
| 20261221/07 | 5 | 8 | 2.39 | -2.18 | 0.21 | -1.05 | -3.41 | 271 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.45 | -10.70 | -9.24 |
| Anthropic announces its own chip before 2028? | 3.89 | -13.00 | -9.11 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.07 | -6.20 | -4.13 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.56 | -4.36 | -3.80 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 5.06 | -5.04 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.42 | 0.00 | 0.42 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.29 | 0.69 | 0.98 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.98 | 0.00 | 0.98 |
| Will India’s Unemployment Rate increase in December? | 2.22 | 0.00 | 2.22 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.55 | 0.00 | 2.55 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.57 | 0.00 | 3.57 |
| Will Spider-Man die in Avengers: Doomsday? | 17.13 | 57.38 | 74.51 |