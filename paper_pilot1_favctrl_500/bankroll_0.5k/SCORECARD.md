# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $15.66 (pessimistic $6.97, optimistic $23.78).
- **Fill PnL** (marked to mid): $-40.61 on 70 fills, $1,659 traded.
- **Net:** $-24.95, pessimistic $-33.64. That is about $-74 per day (pessimistic $-100).
- **Hours with a positive net:** 2 of 9.

- **Open inventory now:** $256.39 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-29.58, pessimistic $-38.27. Inventory at liquidation $251.76 against $256.39 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -4.99% (pessimistic -6.73%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $15.66 (pessimistic $6.97, optimistic $23.78).
- **Fill PnL** (marked to mid): $-40.61 on 70 fills, $1,659 traded.
- **Net:** $-24.95, pessimistic $-33.64. That is about $-74 per day (pessimistic $-100).
- **Hours with a positive net:** 2 of 9.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.45 | -10.70 | -9.24 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.65 | -6.09 | -3.44 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.19 | -1.89 | -1.69 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.05 | 0.00 | 0.05 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 0.14 | 0.00 | 0.14 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 0.14 | 0.00 | 0.14 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.63 | 0.00 | 0.63 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.96 | 0.00 | 0.96 |
| Will India’s Unemployment Rate increase in December? | 1.02 | 0.00 | 1.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Spider-Man die in Avengers: Doomsday? | 3.09 | -0.60 | 2.50 |