# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 273 (235.6 h of data).
- **Reward:** $396.93 (pessimistic $158.69, optimistic $553.28).
- **Fill PnL** (marked to mid): $-161.75 on 944 fills, $25,458 traded.
- **Net:** $235.17, pessimistic $-3.06. That is about $24 per day (pessimistic $-0).
- **Hours with a positive net:** 184 of 273.

- **Open inventory now:** $187.02 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $226.67, pessimistic $-11.56. Inventory at liquidation $178.52 against $187.02 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +47.03% (pessimistic -0.61%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $67.15 (pessimistic $24.57, optimistic $86.49).
- **Fill PnL** (marked to mid): $93.61 on 415 fills, $10,380 traded.
- **Net:** $160.76, pessimistic $118.18. That is about $181 per day (pessimistic $133).
- **Hours with a positive net:** 21 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/23 | 11 | 1 | 0.49 | -1.75 | -1.26 | -1.57 | +0.50 | 251 |
| 20261229/23 | 10 | 3 | 0.88 | -2.22 | -1.34 | -1.95 | +0.83 | 218 |
| 20261230/00 | 10 | 0 | 1.22 | -2.17 | -0.95 | -1.75 | +nan | 216 |
| 20261230/01 | 10 | 3 | 2.13 | -6.37 | -4.25 | -5.75 | -0.91 | 149 |
| 20261230/02 | 11 | 5 | 1.12 | -1.82 | -0.70 | -1.42 | -0.12 | 233 |
| 20261230/03 | 10 | 2 | 0.47 | 1.71 | 2.18 | 1.91 | -0.17 | 199 |
| 20261230/04 | 10 | 1 | 1.37 | 1.32 | 2.69 | 1.86 | +1.00 | 128 |
| 20261230/04 | 11 | 0 | 0.06 | 0.00 | 0.06 | 0.03 | +nan | 128 |
| 20261230/05 | 11 | 4 | 2.35 | 0.00 | 2.35 | 0.95 | -1.33 | 151 |
| 20261230/06 | 11 | 0 | 1.50 | -0.27 | 1.23 | 0.32 | +nan | 151 |
| 20261230/07 | 12 | 1 | 1.10 | 1.73 | 2.83 | 2.18 | +1.00 | 128 |
| 20261230/08 | 11 | 3 | 1.11 | -1.27 | -0.16 | -0.87 | +0.00 | 132 |
| 20261230/09 | 11 | 3 | 1.19 | 5.54 | 6.73 | 6.03 | +1.00 | 125 |
| 20261230/10 | 11 | 0 | 0.38 | -0.37 | 0.01 | -0.23 | +nan | 124 |
| 20261230/10 | 10 | 1 | 0.65 | -1.25 | -0.60 | -1.03 | +0.50 | 129 |
| 20261230/11 | 11 | 4 | 0.92 | 4.30 | 5.22 | 4.60 | -1.00 | 169 |
| 20261230/12 | 11 | 7 | 0.78 | -1.02 | -0.24 | -0.76 | +0.70 | 219 |
| 20261230/13 | 10 | 0 | 0.57 | 0.00 | 0.57 | 0.21 | +nan | 219 |
| 20261230/14 | 10 | 2 | 0.84 | 2.00 | 2.84 | 2.30 | +1.00 | 235 |
| 20261230/15 | 11 | 2 | 1.26 | 2.00 | 3.27 | 2.49 | +1.22 | 237 |
| 20261230/15 | 11 | 0 | 0.10 | -0.50 | -0.40 | -0.46 | +nan | 237 |
| 20261230/16 | 11 | 2 | 1.28 | -5.52 | -4.24 | -5.12 | -2.00 | 226 |
| 20261230/17 | 10 | 7 | 0.85 | 3.51 | 4.36 | 3.82 | +0.69 | 107 |
| 20261230/18 | 12 | 9 | 1.76 | 7.87 | 9.63 | 8.55 | +0.21 | 93 |
| 20261230/19 | 14 | 7 | 1.62 | 8.16 | 9.78 | 8.71 | +0.18 | 176 |
| 20261230/20 | 13 | 13 | 1.90 | 3.41 | 5.31 | 4.02 | -0.57 | 138 |
| 20261230/21 | 13 | 1 | 0.39 | -0.72 | -0.33 | -0.58 | +0.00 | 193 |
| 20261231/00 | 13 | 24 | 1.43 | 7.06 | 8.49 | 7.53 | +0.11 | 218 |
| 20261231/01 | 12 | 16 | 2.05 | 3.73 | 5.78 | 4.38 | -0.29 | 184 |
| 20261231/02 | 12 | 10 | 1.85 | 12.46 | 14.31 | 13.10 | +0.26 | 217 |
| 20261231/03 | 12 | 26 | 2.62 | 8.38 | 10.99 | 9.33 | +0.04 | 250 |
| 20261231/04 | 12 | 18 | 7.29 | 1.24 | 8.54 | 3.84 | +0.08 | 235 |
| 20261231/05 | 11 | 18 | 6.48 | -45.95 | -39.47 | -43.12 | -1.74 | 235 |
| 20261231/05 | 12 | 1 | 3.50 | 1.55 | 5.06 | 2.85 | +0.75 | 242 |
| 20261231/06 | 11 | 11 | 2.75 | 17.20 | 19.95 | 18.18 | -0.30 | 231 |
| 20261231/07 | 12 | 6 | 2.93 | 0.33 | 3.26 | 1.40 | -0.79 | 202 |
| 20261231/08 | 13 | 42 | 2.67 | 18.92 | 21.59 | 19.83 | +0.06 | 191 |
| 20261231/09 | 14 | 17 | 2.90 | 8.64 | 11.54 | 9.50 | +0.00 | 243 |
| 20261231/10 | 15 | 28 | 2.64 | 3.49 | 6.13 | 4.41 | -0.72 | 189 |
| 20261231/11 | 16 | 22 | 2.49 | 3.17 | 5.67 | 4.11 | -0.27 | 226 |
| 20261231/12 | 15 | 10 | 2.18 | -4.80 | -2.62 | -4.02 | +0.07 | 44 |
| 20261231/13 | 17 | 8 | 3.40 | 4.63 | 8.04 | 6.13 | -1.40 | 62 |
| 20261231/14 | 16 | 2 | 2.71 | 3.67 | 6.38 | 4.59 | -0.04 | 56 |
| 20261231/15 | 17 | 24 | 2.18 | 10.24 | 12.42 | 10.99 | +0.08 | 137 |
| 20261231/16 | 17 | 9 | 1.21 | 4.45 | 5.66 | 4.88 | +0.23 | 154 |
| 20261231/16 | 15 | 12 | 1.77 | 3.65 | 5.42 | 4.16 | +0.35 | 207 |
| 20261231/17 | 15 | 56 | 3.56 | 8.76 | 12.33 | 10.12 | +0.62 | 226 |
| 20261231/18 | 16 | 34 | 4.61 | 11.95 | 16.56 | 13.84 | +0.30 | 187 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Cuba effective ceasefire continues through January 31, 2027? | 23.07 | -34.42 | -11.36 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 21.49 | -30.03 | -8.54 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 12.99 | -18.70 | -5.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.55 | -8.00 | -5.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| US x Cuba effective ceasefire continues through January 5, 2027? | 5.99 | 9.66 | 15.65 |
| Israel x Iran ceasefire continues through January 4, 2027? | 5.65 | 10.68 | 16.33 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 16.32 | 0.10 | 16.42 |
| US x Cuba effective ceasefire continues through January 8, 2027? | 3.67 | 16.35 | 20.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 13.26 | 9.37 | 22.63 |
| Israel x Iran ceasefire continues through January 2, 2027? | 8.25 | 17.16 | 25.40 |
| Israel x Iran ceasefire continues through January 31, 2027? | 7.24 | 45.62 | 52.86 |
| US x Iran effective ceasefire continues through December 31, 2026? | 18.30 | 38.52 | 56.82 |