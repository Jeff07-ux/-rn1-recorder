# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 28 (24.1 h of data).
- **Reward:** $111.96 (pessimistic $52.80, optimistic $141.85).
- **Fill PnL** (marked to mid): $-88.52 on 81 fills, $1,730 traded.
- **Net:** $23.44, pessimistic $-35.72. That is about $23 per day (pessimistic $-36).
- **Hours with a positive net:** 17 of 28.

- **Open inventory now:** $232.42 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-13.45, pessimistic $-72.61. Inventory at liquidation $195.53 against $232.42 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +4.69% (pessimistic -7.14%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $91.99 (pessimistic $41.57, optimistic $117.67).
- **Fill PnL** (marked to mid): $-66.69 on 71 fills, $1,487 traded.
- **Net:** $25.30, pessimistic $-25.12. That is about $30 per day (pessimistic $-30).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 4 | 3 | 4.87 | -6.53 | -1.66 | -3.13 | -5.73 | 185 |
| 20261223/17 | 4 | 2 | 5.22 | 1.18 | 6.40 | 4.64 | +4.50 | 190 |
| 20261223/18 | 4 | 1 | 5.04 | -12.95 | -7.91 | -10.60 | +5.50 | 174 |
| 20261223/19 | 4 | 4 | 4.85 | -3.54 | 1.32 | -1.51 | -3.50 | 184 |
| 20261223/19 | 4 | 0 | 0.16 | -1.00 | -0.84 | -0.93 | +nan | 183 |
| 20261223/20 | 4 | 2 | 3.90 | 5.09 | 8.98 | 6.61 | +3.44 | 217 |
| 20261223/21 | 5 | 2 | 8.47 | -8.88 | -0.41 | -5.39 | +1.89 | 232 |
| 20261223/22 | 5 | 7 | 5.83 | -3.45 | 2.37 | -0.91 | -1.04 | 245 |
| 20261223/23 | 4 | 4 | 3.59 | 22.42 | 26.01 | 24.42 | -1.94 | 140 |
| 20261224/00 | 3 | 1 | 6.27 | -2.15 | 4.11 | 1.55 | -4.00 | 145 |
| 20261224/01 | 4 | 0 | 3.45 | 3.32 | 6.77 | 4.96 | +nan | 148 |
| 20261224/01 | 5 | 0 | 3.88 | -1.83 | 2.05 | -0.16 | +nan | 147 |
| 20261224/02 | 5 | 5 | 6.08 | -6.08 | 0.00 | -2.87 | -2.86 | 168 |
| 20261224/03 | 5 | 0 | 4.87 | 0.79 | 5.66 | 3.00 | +nan | 169 |
| 20261224/04 | 5 | 0 | 5.24 | 3.08 | 8.31 | 5.75 | +nan | 172 |
| 20261224/05 | 6 | 9 | 6.49 | 13.60 | 20.10 | 16.79 | -2.41 | 163 |
| 20261224/06 | 6 | 6 | 6.17 | -6.80 | -0.63 | -3.98 | -0.87 | 197 |
| 20261224/10 | 4 | 0 | 0.20 | -14.06 | -13.87 | -13.95 | +nan | 183 |
| 20261224/11 | 6 | 2 | 4.39 | 5.41 | 9.80 | 7.32 | -2.90 | 155 |
| 20261224/12 | 4 | 5 | 4.25 | -5.00 | -0.76 | -3.39 | -0.60 | 179 |
| 20261224/13 | 4 | 1 | 2.65 | 3.17 | 5.82 | 4.13 | -0.50 | 152 |
| 20261224/14 | 5 | 2 | 2.45 | -1.58 | 0.87 | -0.63 | +0.24 | 155 |
| 20261224/15 | 5 | 4 | 1.74 | -30.18 | -28.44 | -29.41 | -14.25 | 195 |
| 20261224/16 | 7 | 2 | 0.99 | 4.25 | 5.24 | 4.66 | +1.00 | 233 |
| 20261224/16 | 7 | 4 | 3.16 | 6.58 | 9.74 | 7.37 | +0.73 | 254 |
| 20261224/17 | 6 | 12 | 2.00 | -39.09 | -37.09 | -38.26 | -8.21 | 191 |
| 20261224/18 | 7 | 1 | 3.00 | -6.20 | -3.21 | -4.94 | +0.00 | 184 |
| 20261224/19 | 5 | 2 | 2.78 | -8.07 | -5.30 | -6.86 | -5.15 | 232 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 3.82 | -25.35 | -21.53 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 13.56 | -20.97 | -7.41 |
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.04 | 0.00 | 0.04 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.06 | 0.00 | 0.06 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.86 | 0.00 | 1.86 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 3.30 | 0.00 | 3.30 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 3.99 | 0.00 | 3.99 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.01 | 0.00 | 5.01 |
| O/U 7.5 Rounds | 2.14 | 4.30 | 6.44 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 24.10 | 0.62 | 24.72 |