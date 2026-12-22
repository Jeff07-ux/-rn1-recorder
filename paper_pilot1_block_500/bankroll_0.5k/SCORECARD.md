# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 48 (41.3 h of data).
- **Reward:** $86.12 (pessimistic $37.70, optimistic $125.34).
- **Fill PnL** (marked to mid): $-41.27 on 230 fills, $5,472 traded.
- **Net:** $44.84, pessimistic $-3.58. That is about $26 per day (pessimistic $-2).
- **Hours with a positive net:** 22 of 48.

- **Open inventory now:** $343.81 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $33.93, pessimistic $-14.49. Inventory at liquidation $332.90 against $343.81 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +8.97% (pessimistic -0.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $45.24 (pessimistic $18.43, optimistic $67.64).
- **Fill PnL** (marked to mid): $-49.10 on 100 fills, $2,810 traded.
- **Net:** $-3.85, pessimistic $-30.66. That is about $-4 per day (pessimistic $-35).
- **Hours with a positive net:** 11 of 24.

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
| 20261221/14 | 4 | 4 | 1.74 | -8.46 | -6.72 | -7.87 | -1.43 | 321 |
| 20261221/15 | 5 | 2 | 1.22 | -0.86 | 0.36 | -0.41 | +0.63 | 303 |
| 20261221/15 | 6 | 2 | 0.60 | 0.99 | 1.59 | 1.22 | -0.01 | 257 |
| 20261221/16 | 6 | 14 | 1.64 | -3.65 | -2.01 | -2.92 | -1.91 | 232 |
| 20261221/17 | 6 | 2 | 3.07 | -14.69 | -11.62 | -13.37 | -20.83 | 262 |
| 20261221/18 | 5 | 7 | 1.33 | -1.77 | -0.44 | -1.19 | -0.19 | 178 |
| 20261221/19 | 7 | 2 | 1.64 | -4.50 | -2.86 | -3.82 | -1.83 | 331 |
| 20261221/20 | 4 | 2 | 2.00 | 3.58 | 5.57 | 4.35 | +1.52 | 283 |
| 20261221/23 | 4 | 4 | 0.95 | 18.06 | 19.01 | 18.43 | -0.50 | 148 |
| 20261222/00 | 5 | 3 | 2.17 | -1.19 | 0.98 | -0.43 | -0.85 | 182 |
| 20261222/01 | 5 | 10 | 2.69 | -2.02 | 0.67 | -0.98 | -0.22 | 277 |
| 20261222/02 | 6 | 9 | 1.22 | -7.80 | -6.57 | -7.29 | -0.20 | 274 |
| 20261222/03 | 5 | 5 | 2.08 | -3.47 | -1.39 | -2.53 | -0.73 | 197 |
| 20261222/04 | 7 | 2 | 1.48 | -1.47 | 0.01 | -0.90 | -2.35 | 206 |
| 20261222/04 | 6 | 2 | 0.77 | -1.42 | -0.65 | -1.11 | -0.50 | 259 |
| 20261222/05 | 6 | 4 | 1.83 | -13.27 | -11.43 | -12.45 | -1.45 | 250 |
| 20261222/06 | 7 | 8 | 3.09 | 9.42 | 12.50 | 10.55 | +0.01 | 401 |
| 20261222/07 | 6 | 3 | 1.51 | -5.35 | -3.84 | -4.83 | +0.20 | 372 |
| 20261222/08 | 6 | 5 | 1.52 | 1.03 | 2.55 | 1.65 | -0.50 | 234 |
| 20261222/09 | 6 | 1 | 0.84 | -6.70 | -5.86 | -6.36 | -4.00 | 281 |
| 20261222/10 | 4 | 2 | 0.22 | -0.23 | -0.00 | -0.15 | -0.33 | 301 |
| 20261222/10 | 4 | 0 | 1.50 | 0.30 | 1.80 | 0.80 | +nan | 289 |
| 20261222/11 | 4 | 2 | 1.84 | -3.47 | -1.63 | -2.77 | -3.10 | 184 |
| 20261222/12 | 5 | 3 | 4.41 | -3.84 | 0.58 | -2.10 | -1.43 | 177 |
| 20261222/13 | 7 | 14 | 3.60 | -13.50 | -9.90 | -11.79 | +0.68 | 126 |
| 20261222/14 | 6 | 5 | 3.00 | 4.55 | 7.55 | 6.05 | +0.41 | 174 |
| 20261222/15 | 7 | 0 | 0.81 | 3.83 | 4.64 | 4.14 | +nan | 178 |
| 20261222/15 | 6 | 5 | 1.68 | -5.18 | -3.50 | -4.57 | -2.65 | 344 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 1.67 | -11.88 | -10.22 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.65 | -9.00 | -5.35 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 0.64 | -4.84 | -4.20 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 1.79 | -4.36 | -2.57 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.90 | -5.04 | -0.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 1.28 | 0.63 | 1.92 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 3.17 | -0.88 | 2.29 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.30 | 0.23 | 2.53 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.48 | -11.19 | 3.29 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 6.32 | -2.56 | 3.77 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |