# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 28 (25.0 h of data).
- **Reward:** $52.74 (pessimistic $21.94, optimistic $76.69).
- **Fill PnL** (marked to mid): $-94.36 on 146 fills, $3,201 traded.
- **Net:** $-41.63, pessimistic $-72.43. That is about $-40 per day (pessimistic $-70).
- **Hours with a positive net:** 10 of 28.

- **Open inventory now:** $222.73 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-50.56, pessimistic $-81.36. Inventory at liquidation $213.80 against $222.73 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -8.33% (pessimistic -14.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $44.85 (pessimistic $18.40, optimistic $65.06).
- **Fill PnL** (marked to mid): $-82.17 on 105 fills, $2,166 traded.
- **Net:** $-37.32, pessimistic $-63.77. That is about $-43 per day (pessimistic $-73).
- **Hours with a positive net:** 8 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.33 | 8.41 | 12.74 | 10.40 | -0.34 | 102 |
| 20261221/01 | 3 | 20 | 2.41 | -26.84 | -24.43 | -25.72 | +0.55 | 167 |
| 20261221/02 | 3 | 6 | 0.61 | 9.62 | 10.22 | 9.83 | -0.33 | 199 |
| 20261221/03 | 3 | 3 | 0.53 | -3.38 | -2.84 | -3.17 | +0.75 | 322 |
| 20261221/04 | 3 | 7 | 0.28 | -4.71 | -4.44 | -4.60 | -0.88 | 197 |
| 20261221/04 | 4 | 3 | 0.74 | -1.61 | -0.87 | -1.31 | -0.49 | 252 |
| 20261221/05 | 3 | 8 | 2.26 | -4.66 | -2.40 | -3.62 | -1.48 | 217 |
| 20261221/06 | 3 | 2 | 1.29 | -9.33 | -8.04 | -8.81 | -11.00 | 253 |
| 20261221/07 | 4 | 8 | 2.28 | -7.10 | -4.82 | -6.04 | -3.41 | 256 |
| 20261221/08 | 4 | 10 | 2.23 | -6.15 | -3.92 | -5.07 | -4.10 | 339 |
| 20261221/09 | 2 | 3 | 1.04 | -4.30 | -3.26 | -3.86 | -0.50 | 279 |
| 20261221/10 | 3 | 0 | 0.06 | -0.36 | -0.30 | -0.33 | +nan | 279 |
| 20261221/10 | 4 | 0 | 0.41 | -4.29 | -3.88 | -4.14 | +nan | 275 |
| 20261221/11 | 2 | 2 | 0.36 | 0.84 | 1.19 | 0.98 | -0.00 | 122 |
| 20261221/12 | 3 | 3 | 0.66 | 1.44 | 2.10 | 1.66 | -0.50 | 104 |
| 20261221/13 | 3 | 9 | 2.44 | -17.11 | -14.67 | -16.14 | -2.52 | 216 |
| 20261221/14 | 4 | 8 | 3.08 | 2.01 | 5.09 | 3.20 | -3.17 | 251 |
| 20261221/15 | 4 | 2 | 1.93 | -5.39 | -3.46 | -4.58 | +1.00 | 241 |
| 20261221/15 | 5 | 0 | 1.14 | -2.34 | -1.20 | -1.95 | +nan | 239 |
| 20261221/16 | 5 | 8 | 2.67 | -10.82 | -8.15 | -9.71 | -2.34 | 201 |
| 20261221/17 | 5 | 2 | 3.71 | -14.89 | -11.18 | -13.36 | -20.83 | 230 |
| 20261221/18 | 4 | 2 | 2.13 | 2.36 | 4.49 | 3.16 | +1.65 | 200 |
| 20261221/19 | 5 | 9 | 1.61 | 5.01 | 6.62 | 5.74 | -0.30 | 258 |
| 20261221/20 | 4 | 2 | 2.92 | 2.68 | 5.60 | 3.85 | +1.52 | 209 |
| 20261221/23 | 3 | 1 | 4.12 | 13.45 | 17.57 | 15.02 | +0.50 | 149 |
| 20261222/00 | 3 | 5 | 2.28 | -7.37 | -5.10 | -6.51 | -0.41 | 106 |
| 20261222/01 | 3 | 5 | 2.95 | -2.25 | 0.71 | -1.00 | -0.00 | 171 |
| 20261222/02 | 5 | 6 | 2.25 | -7.27 | -5.02 | -6.38 | +0.58 | 223 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.31 | -16.92 | -13.61 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.04 | -8.06 | -4.02 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 9.72 | -12.90 | -3.18 |
| Will India’s Unemployment Rate increase in December? | 1.58 | -3.35 | -1.77 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.16 | -1.89 | -1.73 |
| Will 4 Jensen Huang affairs be reported by December 31? | 1.71 | -1.45 | 0.26 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.53 | 0.00 | 0.53 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.57 | 0.00 | 0.57 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.63 | 0.00 | 0.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.01 | 0.00 | 1.01 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 0.65 | 0.67 | 1.32 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.55 | -6.36 | 7.19 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |