# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 15 (12.2 h of data).
- **Reward:** $117.93 (pessimistic $47.74, optimistic $171.76).
- **Fill PnL** (marked to mid): $-39.31 on 81 fills, $2,434 traded.
- **Net:** $78.61, pessimistic $8.43. That is about $155 per day (pessimistic $17).
- **Hours with a positive net:** 12 of 15.

- **Open inventory now:** $1,369.74 across 26 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $40.41, pessimistic $-29.77. Inventory at liquidation $1,331.54 against $1,369.74 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.57% (pessimistic +0.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 31 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 15 (12.2 h of data).
- **Reward:** $117.93 (pessimistic $47.74, optimistic $171.76).
- **Fill PnL** (marked to mid): $-39.31 on 81 fills, $2,434 traded.
- **Net:** $78.61, pessimistic $8.43. That is about $155 per day (pessimistic $17).
- **Hours with a positive net:** 12 of 15.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |
| 20261219/18 | 37 | 12 | 9.10 | -10.89 | -1.79 | -7.19 | -0.09 | 657 |
| 20261219/19 | 36 | 10 | 12.08 | -21.34 | -9.27 | -18.26 | -0.31 | 738 |
| 20261219/20 | 36 | 2 | 10.14 | 2.28 | 12.42 | 7.08 | +0.38 | 787 |
| 20261219/21 | 38 | 3 | 7.79 | -1.80 | 5.99 | 1.47 | +1.60 | 861 |
| 20261219/21 | 37 | 3 | 5.01 | -3.05 | 1.96 | -0.90 | -0.11 | 909 |
| 20261219/22 | 36 | 0 | 8.92 | 4.84 | 13.75 | 8.61 | +nan | 914 |
| 20261219/23 | 33 | 1 | 7.78 | -2.97 | 4.81 | 0.55 | +0.50 | 923 |
| 20261220/00 | 37 | 11 | 7.25 | -6.38 | 0.88 | -3.24 | -1.04 | 1,183 |
| 20261220/01 | 37 | 7 | 8.02 | -23.46 | -15.45 | -20.16 | -3.35 | 1,304 |
| 20261220/02 | 32 | 9 | 5.56 | 8.15 | 13.71 | 10.29 | +0.85 | 1,370 |
| 20261220/02 | 31 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 1,370 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| US x Iran effective ceasefire continues through December 25, 2026? | 2.52 | -12.00 | -9.48 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.48 | -9.50 | -9.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -8.50 | -8.14 |
| Will the average Ornn H100 rental price in January 2027 be above $2.90? | 0.58 | -3.00 | -2.42 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 1.39 | -3.76 | -2.37 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 1.49 | -3.28 | -1.78 |
| Marco Rubio out as Secretary of State by June 30, 2027? | 1.71 | -3.00 | -1.29 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 5.98 | 0.00 | 5.98 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 3.31 | 3.35 | 6.66 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.85 | 1.23 | 8.08 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.28 | 8.00 | 8.28 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 12.02 | -0.08 | 11.95 |
| Will Spider-Man die in Avengers: Doomsday? | 8.73 | 3.32 | 12.05 |