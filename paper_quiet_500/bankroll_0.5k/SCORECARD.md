# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 141 (121.3 h of data).
- **Reward:** $180.74 (pessimistic $77.91, optimistic $258.51).
- **Fill PnL** (marked to mid): $-240.46 on 214 fills, $5,885 traded.
- **Net:** $-59.72, pessimistic $-162.55. That is about $-12 per day (pessimistic $-32).
- **Hours with a positive net:** 93 of 141.

- **Open inventory now:** $206.09 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-66.42, pessimistic $-169.25. Inventory at liquidation $199.39 against $206.09 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -11.94% (pessimistic -32.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $22.68 (pessimistic $11.66, optimistic $35.17).
- **Fill PnL** (marked to mid): $-33.44 on 18 fills, $627 traded.
- **Net:** $-10.76, pessimistic $-21.78. That is about $-12 per day (pessimistic $-25).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/11 | 8 | 4 | 0.96 | -41.40 | -40.44 | -41.02 | -4.22 | 148 |
| 20261224/12 | 6 | 4 | 2.33 | -0.91 | 1.42 | -0.06 | -0.50 | 164 |
| 20261224/13 | 8 | 0 | 1.60 | -0.80 | 0.80 | -0.37 | +nan | 164 |
| 20261224/14 | 8 | 3 | 1.00 | 2.00 | 3.00 | 2.38 | -5.50 | 103 |
| 20261224/15 | 7 | 3 | 1.28 | -8.00 | -6.72 | -7.45 | -3.67 | 119 |
| 20261224/16 | 6 | 7 | 0.28 | -9.13 | -8.85 | -9.01 | -3.17 | 127 |
| 20261224/16 | 6 | 7 | 0.66 | -2.59 | -1.93 | -2.33 | -3.17 | 142 |
| 20261224/17 | 7 | 1 | 1.33 | 6.72 | 8.06 | 7.30 | -2.50 | 88 |
| 20261224/18 | 8 | 0 | 1.69 | -0.52 | 1.17 | 0.21 | +nan | 88 |
| 20261224/19 | 7 | 0 | 0.93 | 5.72 | 6.65 | 6.08 | +nan | 93 |
| 20261224/20 | 7 | 0 | 0.90 | 0.00 | 0.90 | 0.31 | +nan | 93 |
| 20261224/21 | 8 | 2 | 0.65 | -7.27 | -6.62 | -7.02 | +1.00 | 103 |
| 20261224/21 | 7 | 0 | 0.18 | 0.00 | 0.18 | 0.07 | +nan | 103 |
| 20261224/22 | 6 | 2 | 0.93 | -2.02 | -1.09 | -1.61 | -1.50 | 137 |
| 20261224/23 | 7 | 0 | 2.55 | 4.49 | 7.04 | 5.34 | +nan | 142 |
| 20261225/00 | 7 | 3 | 2.03 | 3.74 | 5.78 | 5.08 | +0.50 | 117 |
| 20261225/01 | 8 | 0 | 0.88 | 3.00 | 3.88 | 3.37 | +nan | 120 |
| 20261225/02 | 8 | 0 | 1.23 | -0.99 | 0.24 | -0.46 | +nan | 119 |
| 20261225/03 | 8 | 0 | 0.16 | 0.62 | 0.78 | 0.68 | +nan | 120 |
| 20261225/03 | 7 | 0 | 1.27 | -0.62 | 0.65 | -0.05 | +nan | 119 |
| 20261225/04 | 7 | 0 | 1.30 | -1.85 | -0.55 | -1.26 | +nan | 93 |
| 20261225/05 | 8 | 0 | 1.49 | -0.62 | 0.88 | 0.02 | +nan | 93 |
| 20261225/06 | 8 | 2 | 0.76 | -5.71 | -4.95 | -5.37 | -1.00 | 116 |
| 20261225/07 | 7 | 0 | 0.84 | -6.47 | -5.63 | -6.11 | +nan | 110 |
| 20261225/08 | 7 | 0 | 0.66 | 1.62 | 2.28 | 1.86 | +nan | 111 |
| 20261225/08 | 7 | 0 | 0.27 | 0.00 | 0.27 | 0.11 | +nan | 111 |
| 20261225/09 | 7 | 0 | 1.02 | -1.00 | 0.02 | -0.53 | +nan | 110 |
| 20261225/10 | 7 | 2 | 0.66 | -3.13 | -2.47 | -2.83 | -1.17 | 153 |
| 20261225/11 | 7 | 1 | 0.52 | -1.60 | -1.08 | -1.37 | +0.50 | 185 |
| 20261225/12 | 7 | 0 | 0.39 | -0.00 | 0.39 | 0.13 | +nan | 185 |
| 20261225/13 | 7 | 0 | 0.90 | 0.00 | 0.90 | 0.36 | +nan | 185 |
| 20261225/17 | 7 | 0 | 0.46 | -5.74 | -5.28 | -5.64 | +nan | 179 |
| 20261225/18 | 7 | 0 | 1.08 | 1.62 | 2.70 | 2.15 | +nan | 181 |
| 20261225/19 | 7 | 0 | 0.34 | -1.25 | -0.92 | -1.12 | +nan | 180 |
| 20261225/20 | 7 | 0 | 0.58 | -0.37 | 0.21 | -0.13 | +nan | 179 |
| 20261225/21 | 7 | 0 | 2.97 | -2.50 | 0.47 | -0.28 | +nan | 177 |
| 20261225/22 | 7 | 2 | 0.45 | 3.24 | 3.69 | 3.43 | +0.75 | 232 |
| 20261225/22 | 6 | 2 | 0.15 | 3.00 | 3.15 | 3.06 | +0.00 | 111 |
| 20261225/23 | 5 | 0 | 2.11 | -2.50 | -0.39 | -1.23 | +nan | 109 |
| 20261226/00 | 7 | 0 | 1.58 | -0.00 | 1.58 | 0.69 | +nan | 109 |
| 20261226/01 | 7 | 0 | 0.74 | -2.53 | -1.79 | -2.23 | +nan | 106 |
| 20261226/02 | 7 | 0 | 0.51 | -12.94 | -12.43 | -12.76 | +nan | 93 |
| 20261226/03 | 8 | 0 | 1.10 | -0.02 | 1.08 | 0.54 | +nan | 93 |
| 20261226/04 | 7 | 0 | 0.43 | 2.87 | 3.30 | 3.08 | +nan | 96 |
| 20261226/04 | 7 | 5 | 0.84 | -8.50 | -7.66 | -8.15 | -3.34 | 113 |
| 20261226/05 | 8 | 3 | 1.74 | 2.67 | 4.41 | 3.50 | +0.93 | 117 |
| 20261226/06 | 8 | 1 | 1.64 | -1.44 | 0.21 | -0.24 | +1.00 | 125 |
| 20261226/07 | 7 | 2 | 1.54 | -4.94 | -3.40 | -4.18 | -4.00 | 206 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.71 | -73.20 |
| US x Iran effective ceasefire continues through December 31, 2026? | 8.46 | -24.34 | -15.88 |
| US x Iran effective ceasefire continues through January 8, 2027? | 4.38 | -19.70 | -15.32 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.47 | -8.00 | -5.53 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.34 | -5.62 | -4.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.10 | -11.00 | -3.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.65 | -0.07 | 3.57 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.41 | 0.00 | 4.41 |
| Will the Ornn H100 Index be between $2.50 and $2.75 on December 31, 2026? | 5.41 | -0.70 | 4.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.76 | 0.00 | 4.76 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.28 | 0.00 | 5.28 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |
| Cuban regime falls by December 31, 2027? | 9.74 | -0.02 | 9.72 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.67 | 9.37 | 19.05 |