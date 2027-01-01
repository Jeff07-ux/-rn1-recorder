# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 230 (225.8 h of data).
- **Reward:** $257.04 (pessimistic $76.59, optimistic $282.72).
- **Fill PnL** (marked to mid): $-17.04 on 543 fills, $11,734 traded.
- **Net:** $240.00, pessimistic $59.55. That is about $26 per day (pessimistic $6).
- **Hours with a positive net:** 177 of 230.

- **Open inventory now:** $119.35 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $238.45, pessimistic $58.00. Inventory at liquidation $117.80 against $119.35 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +48.00% (pessimistic +11.91%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.7 h of data).
- **Reward:** $44.38 (pessimistic $13.24, optimistic $50.56).
- **Fill PnL** (marked to mid): $11.55 on 65 fills, $1,636 traded.
- **Net:** $55.93, pessimistic $24.79. That is about $62 per day (pessimistic $27).
- **Hours with a positive net:** 22 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/12 | 7 | 5 | 0.58 | 1.24 | 1.81 | 1.38 | -0.47 | 317 |
| 20261230/13 | 7 | 0 | 0.17 | -0.91 | -0.75 | -0.84 | +nan | 316 |
| 20261230/14 | 7 | 0 | 0.93 | -1.65 | -0.71 | -1.36 | +nan | 314 |
| 20261230/15 | 7 | 4 | 1.40 | 3.54 | 4.94 | 3.76 | +0.77 | 340 |
| 20261230/16 | 7 | 3 | 0.41 | 2.59 | 3.01 | 2.65 | -0.11 | 118 |
| 20261230/17 | 8 | 8 | 3.99 | -1.64 | 2.35 | -1.01 | -1.83 | 148 |
| 20261230/18 | 7 | 5 | 1.06 | -2.57 | -1.51 | -2.40 | -1.03 | 175 |
| 20261230/19 | 7 | 0 | 1.12 | -1.55 | -0.43 | -1.16 | +nan | 149 |
| 20261230/20 | 7 | 7 | 1.82 | -1.29 | 0.53 | -0.83 | -0.51 | 133 |
| 20261230/21 | 7 | 1 | 0.21 | -1.33 | -1.12 | -1.29 | +0.50 | 131 |
| 20261231/00 | 5 | 3 | 1.15 | 6.19 | 7.34 | 6.53 | +0.13 | 119 |
| 20261231/01 | 6 | 3 | 1.14 | 1.83 | 2.97 | 2.22 | -0.15 | 112 |
| 20261231/02 | 6 | 11 | 1.20 | 4.53 | 5.73 | 4.96 | +0.64 | 122 |
| 20261231/03 | 6 | 8 | 3.73 | -2.69 | 1.04 | -2.28 | +0.19 | 207 |
| 20261231/04 | 6 | 14 | 2.57 | -6.71 | -4.14 | -5.89 | +0.21 | 198 |
| 20261231/05 | 6 | 3 | 2.16 | -4.56 | -2.40 | -4.30 | +0.52 | 77 |
| 20261231/06 | 6 | 5 | 0.97 | 3.47 | 4.45 | 3.66 | +0.77 | 168 |
| 20261231/07 | 6 | 0 | 1.21 | 0.16 | 1.37 | 0.43 | +nan | 168 |
| 20261231/08 | 6 | 2 | 1.17 | -2.81 | -1.65 | -2.53 | -0.56 | 145 |
| 20261231/09 | 7 | 14 | 0.58 | 6.12 | 6.70 | 6.33 | +0.30 | 64 |
| 20261231/10 | 6 | 4 | 0.58 | 1.16 | 1.73 | 1.33 | +0.19 | 213 |
| 20261231/11 | 7 | 15 | 1.71 | -1.02 | 0.69 | -0.50 | +0.45 | 135 |
| 20261231/12 | 5 | 2 | 1.70 | -2.02 | -0.32 | -1.75 | +0.57 | 48 |
| 20261231/13 | 5 | 1 | 1.69 | -0.55 | 1.14 | -0.14 | +0.00 | 13 |
| 20261231/14 | 5 | 1 | 0.97 | -0.80 | 0.17 | -0.60 | -0.10 | 94 |
| 20261231/15 | 5 | 1 | 0.82 | 1.21 | 2.04 | 1.41 | +1.45 | 6 |
| 20261231/16 | 5 | 0 | 0.95 | -0.53 | 0.42 | -0.34 | +nan | 5 |
| 20261231/17 | 5 | 0 | 1.27 | 0.04 | 1.30 | 0.47 | +nan | 5 |
| 20261231/18 | 5 | 0 | 2.60 | -0.67 | 1.93 | 0.44 | +nan | 5 |
| 20261231/19 | 5 | 0 | 2.94 | 0.00 | 2.94 | 1.20 | +nan | 5 |
| 20261231/20 | 5 | 3 | 2.80 | 8.01 | 10.81 | 9.34 | +1.76 | 96 |
| 20261231/21 | 4 | 5 | 3.02 | -0.60 | 2.42 | 0.63 | +0.90 | 104 |
| 20261231/22 | 3 | 3 | 1.60 | 2.13 | 3.73 | 2.80 | +4.50 | 16 |
| 20261231/23 | 4 | 3 | 3.72 | -1.81 | 1.91 | -1.02 | -0.20 | 14 |
| 20270101/00 | 5 | 0 | 4.54 | -2.49 | 2.05 | -1.30 | +nan | 12 |
| 20270101/01 | 6 | 7 | 2.11 | -0.15 | 1.96 | 0.49 | -0.41 | 82 |
| 20270101/02 | 5 | 2 | 4.78 | 0.73 | 5.51 | 1.55 | +0.00 | 81 |
| 20270101/03 | 5 | 0 | 1.08 | -2.43 | -1.35 | -2.23 | +nan | 67 |
| 20270101/09 | 5 | 0 | 0.12 | 0.08 | 0.20 | 0.11 | +nan | 66 |
| 20270101/10 | 5 | 8 | 0.62 | -0.53 | 0.09 | -0.39 | -0.08 | 67 |
| 20270101/11 | 5 | 3 | 0.45 | -0.47 | -0.01 | -0.31 | +0.69 | 74 |
| 20270101/12 | 6 | 1 | 1.31 | 1.43 | 2.74 | 1.69 | +0.75 | 69 |
| 20270101/13 | 6 | 0 | 1.10 | -0.02 | 1.08 | 0.20 | +nan | 69 |
| 20270101/14 | 7 | 3 | 0.52 | 2.35 | 2.86 | 2.50 | +0.04 | 121 |
| 20270101/15 | 5 | 2 | 1.28 | 1.27 | 2.55 | 1.66 | +0.50 | 168 |
| 20270101/16 | 6 | 12 | 3.15 | -0.33 | 2.82 | 0.57 | -0.20 | 97 |
| 20270101/17 | 7 | 4 | 1.59 | -0.98 | 0.61 | -0.54 | -0.98 | 100 |
| 20270101/18 | 7 | 7 | 1.06 | 6.10 | 7.16 | 6.46 | +0.73 | 119 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.22 | -21.27 | -17.04 |
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 7.04 | -12.02 | -4.98 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 8.86 | -12.60 | -3.74 |
| Will the average Ornn H200 rental price in January 2027 be above $4.00? | 1.25 | -4.72 | -3.47 |
| Pete Hegseth out as Secretary of Defense by January 31, 2027? | 0.62 | -3.50 | -2.88 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 0.90 | -3.40 | -2.50 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 5.10 | 4.71 | 9.81 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | 0.54 | 12.23 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 4.54 | 12.34 | 16.88 |
| Israel x Iran ceasefire continues through January 1, 2027? | 7.20 | 9.71 | 16.91 |
| Will the U.S. invade Cuba in 2026? | 3.18 | 22.65 | 25.83 |
| US x Iran effective ceasefire continues through December 31, 2026? | 1.27 | 28.37 | 29.64 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 14.77 | 17.87 | 32.65 |