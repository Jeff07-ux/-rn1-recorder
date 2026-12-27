# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 166 (143.1 h of data).
- **Reward:** $329.90 (pessimistic $139.03, optimistic $472.69).
- **Fill PnL** (marked to mid): $-203.19 on 769 fills, $16,622 traded.
- **Net:** $126.71, pessimistic $-64.16. That is about $21 per day (pessimistic $-11).
- **Hours with a positive net:** 103 of 166.

- **Open inventory now:** $190.33 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $120.84, pessimistic $-70.03. Inventory at liquidation $184.46 against $190.33 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +25.34% (pessimistic -12.83%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $31.12 (pessimistic $12.51, optimistic $48.56).
- **Fill PnL** (marked to mid): $11.27 on 97 fills, $2,074 traded.
- **Net:** $42.40, pessimistic $23.78. That is about $49 per day (pessimistic $28).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/08 | 6 | 0 | 1.12 | -0.49 | 0.63 | -0.07 | +nan | 197 |
| 20261225/09 | 7 | 6 | 2.43 | -10.09 | -7.66 | -9.23 | +0.08 | 245 |
| 20261225/10 | 9 | 14 | 4.25 | 15.73 | 19.98 | 17.72 | -2.51 | 180 |
| 20261225/11 | 9 | 3 | 2.17 | 4.89 | 7.07 | 5.70 | -3.80 | 222 |
| 20261225/12 | 8 | 11 | 1.93 | -5.04 | -3.11 | -4.32 | -4.13 | 240 |
| 20261225/13 | 7 | 0 | 1.25 | 2.37 | 3.63 | 2.79 | +nan | 242 |
| 20261225/17 | 8 | 0 | 0.83 | -4.45 | -3.63 | -4.16 | +nan | 238 |
| 20261225/18 | 9 | 0 | 2.05 | 2.18 | 4.23 | 2.95 | +nan | 240 |
| 20261225/19 | 9 | 3 | 1.95 | 0.26 | 2.22 | 1.00 | -0.89 | 235 |
| 20261225/20 | 9 | 4 | 1.09 | 2.88 | 3.97 | 3.23 | -0.62 | 133 |
| 20261225/21 | 10 | 0 | 1.31 | 0.18 | 1.49 | 0.62 | +nan | 133 |
| 20261225/22 | 10 | 11 | 1.56 | -12.34 | -10.78 | -11.84 | -1.45 | 137 |
| 20261225/22 | 9 | 0 | 0.22 | 0.00 | 0.22 | 0.08 | +nan | 137 |
| 20261225/23 | 9 | 8 | 1.98 | 5.84 | 7.82 | 6.52 | -0.04 | 150 |
| 20261226/00 | 10 | 2 | 0.73 | -0.41 | 0.32 | -0.12 | -1.56 | 155 |
| 20261226/01 | 9 | 2 | 1.49 | -2.77 | -1.29 | -2.25 | -1.75 | 167 |
| 20261226/02 | 9 | 6 | 4.65 | -6.14 | -1.49 | -4.09 | -0.62 | 246 |
| 20261226/03 | 9 | 11 | 3.11 | -11.52 | -8.41 | -10.25 | -1.27 | 230 |
| 20261226/04 | 9 | 4 | 1.12 | 0.39 | 1.51 | 0.74 | -5.01 | 198 |
| 20261226/04 | 10 | 6 | 1.84 | -17.47 | -15.63 | -16.73 | -3.83 | 210 |
| 20261226/05 | 9 | 13 | 3.93 | 3.48 | 7.41 | 5.11 | +0.27 | 173 |
| 20261226/06 | 10 | 11 | 4.15 | 3.08 | 7.23 | 4.73 | +0.18 | 221 |
| 20261226/07 | 9 | 23 | 3.39 | -1.49 | 1.90 | -0.24 | -0.81 | 132 |
| 20261226/08 | 10 | 4 | 3.25 | 0.23 | 3.48 | 1.68 | -2.98 | 117 |
| 20261226/09 | 8 | 4 | 1.17 | -0.61 | 0.56 | -0.17 | -0.19 | 123 |
| 20261226/09 | 10 | 4 | 0.70 | 4.15 | 4.85 | 4.40 | +0.78 | 120 |
| 20261226/10 | 9 | 1 | 1.22 | 0.13 | 1.35 | 0.56 | -1.00 | 115 |
| 20261226/11 | 9 | 3 | 1.24 | -0.57 | 0.67 | -0.11 | +1.09 | 175 |
| 20261226/12 | 9 | 0 | 2.21 | -1.21 | 1.00 | -0.20 | +nan | 174 |
| 20261226/13 | 8 | 3 | 1.13 | 1.57 | 2.70 | 2.04 | +0.99 | 96 |
| 20261226/14 | 10 | 10 | 1.85 | 4.75 | 6.60 | 5.43 | +0.32 | 83 |
| 20261226/15 | 11 | 0 | 0.42 | -0.06 | 0.36 | 0.10 | +nan | 83 |
| 20261226/15 | 9 | 7 | 1.47 | 0.37 | 1.84 | 1.01 | -2.01 | 128 |
| 20261226/16 | 11 | 11 | 2.41 | 6.58 | 8.99 | 7.69 | -0.94 | 97 |
| 20261226/17 | 12 | 2 | 3.39 | -0.09 | 3.30 | 1.38 | -0.73 | 161 |
| 20261226/18 | 8 | 11 | 1.56 | -1.33 | 0.23 | -0.73 | -0.01 | 103 |
| 20261226/19 | 8 | 14 | 2.38 | 8.84 | 11.21 | 9.90 | +0.99 | 109 |
| 20261226/20 | 10 | 1 | 0.90 | -1.09 | -0.19 | -0.75 | +0.00 | 110 |
| 20261226/23 | 11 | 11 | 1.17 | -1.12 | 0.06 | -0.66 | +0.33 | 185 |
| 20261227/00 | 11 | 2 | 1.19 | -2.47 | -1.28 | -2.04 | +1.27 | 119 |
| 20261227/01 | 11 | 1 | 0.92 | 0.51 | 1.43 | 0.83 | +0.50 | 124 |
| 20261227/02 | 11 | 2 | 0.95 | 2.87 | 3.82 | 3.23 | +0.78 | 180 |
| 20261227/03 | 11 | 3 | 0.94 | -2.68 | -1.74 | -2.33 | +0.52 | 142 |
| 20261227/04 | 12 | 3 | 0.47 | -6.52 | -6.05 | -6.36 | -0.28 | 151 |
| 20261227/04 | 13 | 1 | 0.44 | 0.08 | 0.52 | 0.24 | +0.50 | 147 |
| 20261227/05 | 11 | 1 | 0.69 | 2.74 | 3.43 | 3.01 | +1.00 | 169 |
| 20261227/06 | 12 | 0 | 0.81 | -5.45 | -4.63 | -5.12 | +nan | 164 |
| 20261227/07 | 12 | 2 | 1.50 | 1.87 | 3.37 | 2.43 | -0.88 | 190 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will PPI YoY be 5.2% or less in December? | 1.65 | -9.50 | -7.85 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will Paul win by KO/TKO/DQ? | 6.45 | -13.51 | -7.06 |
| Trump tries to fire Warsh by December 31, 2027? | 1.30 | -4.00 | -2.70 |
| Will Sheikh Hasina return to Bangladesh by March 31, 2027? | 5.65 | -0.73 | 4.92 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.04 | 0.00 | 5.04 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 19.95 | -0.53 | 19.43 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.62 | 5.64 | 24.26 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 14.24 | 17.37 | 31.61 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |