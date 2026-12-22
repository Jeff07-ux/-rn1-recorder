# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 29 (25.0 h of data).
- **Reward:** $64.53 (pessimistic $26.32, optimistic $91.44).
- **Fill PnL** (marked to mid): $-159.85 on 130 fills, $2,416 traded.
- **Net:** $-95.32, pessimistic $-133.52. That is about $-91 per day (pessimistic $-128).
- **Hours with a positive net:** 10 of 29.

- **Open inventory now:** $349.14 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-107.66, pessimistic $-145.86. Inventory at liquidation $336.80 against $349.14 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -19.06% (pessimistic -26.70%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $52.97 (pessimistic $21.74, optimistic $74.93).
- **Fill PnL** (marked to mid): $-135.01 on 110 fills, $2,054 traded.
- **Net:** $-82.04, pessimistic $-113.27. That is about $-94 per day (pessimistic $-130).
- **Hours with a positive net:** 8 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/13 | 4 | 8 | 2.05 | -16.96 | -14.91 | -16.17 | -3.95 | 168 |
| 20261221/14 | 2 | 4 | 2.48 | 3.02 | 5.51 | 3.93 | -2.42 | 170 |
| 20261221/15 | 4 | 0 | 2.45 | -5.39 | -2.94 | -4.37 | +nan | 164 |
| 20261221/15 | 4 | 0 | 1.32 | -2.32 | -1.00 | -1.85 | +nan | 162 |
| 20261221/16 | 4 | 8 | 3.25 | -3.19 | 0.06 | -1.79 | -2.34 | 170 |
| 20261221/17 | 5 | 2 | 4.35 | -14.84 | -10.49 | -13.01 | -20.83 | 199 |
| 20261221/18 | 3 | 1 | 2.13 | 0.98 | 3.12 | 1.81 | +1.50 | 110 |
| 20261221/19 | 5 | 6 | 2.11 | -3.07 | -0.96 | -2.10 | -1.24 | 279 |
| 20261221/20 | 4 | 11 | 2.74 | -3.57 | -0.83 | -2.46 | +0.05 | 137 |
| 20261221/23 | 4 | 3 | 5.24 | -32.59 | -27.35 | -30.57 | +0.12 | 185 |
| 20261222/00 | 3 | 2 | 2.20 | -12.33 | -10.13 | -11.56 | -1.27 | 185 |
| 20261222/01 | 4 | 11 | 2.87 | -3.00 | -0.13 | -1.98 | -0.66 | 219 |
| 20261222/02 | 5 | 10 | 2.11 | -22.88 | -20.77 | -21.96 | -0.27 | 232 |
| 20261222/03 | 4 | 4 | 1.71 | -4.74 | -3.03 | -3.88 | +1.35 | 206 |
| 20261222/04 | 4 | 2 | 0.73 | 4.71 | 5.43 | 4.97 | -4.01 | 284 |
| 20261222/04 | 5 | 3 | 1.00 | 8.15 | 9.16 | 8.56 | -0.25 | 232 |
| 20261222/05 | 4 | 9 | 2.83 | 3.51 | 6.34 | 4.74 | +0.82 | 154 |
| 20261222/06 | 5 | 3 | 2.48 | 4.58 | 7.05 | 5.68 | +0.83 | 147 |
| 20261222/07 | 5 | 3 | 2.05 | -5.07 | -3.02 | -4.25 | -2.50 | 115 |
| 20261222/08 | 6 | 10 | 2.96 | -7.48 | -4.52 | -6.43 | -0.23 | 233 |
| 20261222/09 | 5 | 0 | 1.31 | -3.04 | -1.73 | -2.59 | +nan | 230 |
| 20261222/10 | 5 | 1 | 0.36 | -7.13 | -6.76 | -6.99 | -1.00 | 266 |
| 20261222/10 | 5 | 3 | 1.53 | 2.34 | 3.88 | 2.96 | -1.50 | 230 |
| 20261222/11 | 5 | 0 | 1.71 | -2.01 | -0.30 | -1.35 | +nan | 222 |
| 20261222/12 | 5 | 8 | 2.46 | -0.44 | 2.02 | 0.66 | +0.72 | 219 |
| 20261222/13 | 5 | 7 | 3.54 | -27.48 | -23.93 | -25.60 | -2.67 | 237 |
| 20261222/14 | 6 | 7 | 2.42 | 7.69 | 10.11 | 8.61 | -0.30 | 229 |
| 20261222/15 | 7 | 0 | 1.09 | -5.13 | -4.04 | -4.73 | +nan | 224 |
| 20261222/15 | 6 | 4 | 1.03 | -12.18 | -11.14 | -11.80 | -5.72 | 349 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.09 | -14.31 | -12.23 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.63 | -13.00 | -11.37 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 3.76 | -11.81 | -8.05 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 2.51 | -9.19 | -6.68 |
| Will 4 Jensen Huang affairs be reported by December 31? | 5.04 | -7.25 | -2.21 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 2.94 | -3.83 | -0.89 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 2.49 | -1.19 | 1.30 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 1.42 | 0.00 | 1.42 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between 0.1% and 0.3%? | 1.59 | 0.00 | 1.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.74 | 0.00 | 1.74 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.15 | 0.00 | 2.15 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 2.47 | 0.45 | 2.92 |
| Liu Guoliang purged by December 31, 2027? | 2.12 | 1.40 | 3.52 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |