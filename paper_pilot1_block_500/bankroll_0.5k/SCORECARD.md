# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 153 (131.5 h of data).
- **Reward:** $315.98 (pessimistic $133.62, optimistic $450.78).
- **Fill PnL** (marked to mid): $-199.43 on 717 fills, $15,874 traded.
- **Net:** $116.55, pessimistic $-65.81. That is about $21 per day (pessimistic $-12).
- **Hours with a positive net:** 95 of 153.

- **Open inventory now:** $161.11 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $113.81, pessimistic $-68.55. Inventory at liquidation $158.37 against $161.11 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +23.31% (pessimistic -13.16%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $48.61 (pessimistic $19.57, optimistic $70.62).
- **Fill PnL** (marked to mid): $-24.10 on 146 fills, $3,371 traded.
- **Net:** $24.51, pessimistic $-4.53. That is about $29 per day (pessimistic $-5).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/21 | 10 | 0 | 0.46 | -0.94 | -0.48 | -0.72 | +nan | 153 |
| 20261224/22 | 11 | 1 | 0.95 | -18.24 | -17.29 | -17.87 | +0.00 | 136 |
| 20261224/23 | 10 | 1 | 1.44 | -8.51 | -7.07 | -7.97 | -6.80 | 183 |
| 20261225/00 | 8 | 2 | 1.45 | 9.42 | 10.87 | 9.97 | -0.85 | 199 |
| 20261225/01 | 7 | 1 | 1.13 | 1.70 | 2.83 | 2.11 | -1.40 | 138 |
| 20261225/02 | 8 | 9 | 2.89 | 1.73 | 4.62 | 3.07 | -0.12 | 222 |
| 20261225/03 | 6 | 0 | 0.71 | -1.39 | -0.68 | -1.09 | +nan | 221 |
| 20261225/03 | 7 | 1 | 1.33 | -5.48 | -4.15 | -4.97 | -4.50 | 254 |
| 20261225/04 | 8 | 5 | 1.63 | 4.67 | 6.30 | 5.28 | -2.54 | 150 |
| 20261225/05 | 7 | 9 | 2.73 | -0.07 | 2.66 | 1.03 | +0.05 | 251 |
| 20261225/06 | 7 | 5 | 1.81 | -7.05 | -5.24 | -6.33 | -1.58 | 172 |
| 20261225/07 | 8 | 7 | 4.12 | 0.04 | 4.16 | 1.72 | -1.21 | 197 |
| 20261225/08 | 7 | 0 | 2.63 | 0.03 | 2.66 | 0.95 | +nan | 198 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will PPI YoY be 5.2% or less in December? | 1.33 | -9.50 | -8.17 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will Paul win by KO/TKO/DQ? | 6.45 | -13.51 | -7.06 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 4.81 | -7.60 | -2.79 |
| Will Sheikh Hasina return to Bangladesh by March 31, 2027? | 5.65 | -0.73 | 4.92 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.04 | 0.00 | 5.04 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 16.36 | -0.53 | 15.83 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.08 | 3.60 | 21.68 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 12.46 | 15.81 | 28.27 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |