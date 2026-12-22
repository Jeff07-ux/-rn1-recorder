# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 26 (23.0 h of data).
- **Reward:** $88.36 (pessimistic $37.55, optimistic $124.25).
- **Fill PnL** (marked to mid): $-51.85 on 198 fills, $3,685 traded.
- **Net:** $36.51, pessimistic $-14.30. That is about $38 per day (pessimistic $-15).
- **Hours with a positive net:** 14 of 26.

- **Open inventory now:** $306.88 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $24.82, pessimistic $-25.99. Inventory at liquidation $295.19 against $306.88 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +3.65% (pessimistic -1.43%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $73.92 (pessimistic $31.55, optimistic $107.31).
- **Fill PnL** (marked to mid): $-8.41 on 154 fills, $2,760 traded.
- **Net:** $65.51, pessimistic $23.14. That is about $75 per day (pessimistic $26).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 16 | 8.30 | -17.05 | -8.75 | -13.55 | -1.16 | 157 |
| 20261221/01 | 9 | 28 | 6.14 | -26.39 | -20.25 | -23.89 | +0.56 | 131 |
| 20261221/02 | 10 | 9 | 2.66 | -1.68 | 0.98 | -0.62 | -0.90 | 172 |
| 20261221/03 | 11 | 6 | 2.63 | 4.08 | 6.71 | 5.20 | -10.43 | 153 |
| 20261221/04 | 10 | 5 | 2.66 | -4.46 | -1.80 | -3.21 | -5.81 | 141 |
| 20261221/04 | 10 | 3 | 1.39 | -0.25 | 1.14 | 0.35 | -0.49 | 197 |
| 20261221/05 | 9 | 6 | 5.08 | 10.19 | 15.27 | 12.53 | -3.50 | 96 |
| 20261221/06 | 10 | 23 | 4.12 | -42.57 | -38.45 | -40.66 | -4.93 | 393 |
| 20261221/07 | 9 | 8 | 2.53 | -1.52 | 1.01 | -0.34 | -3.41 | 361 |
| 20261221/08 | 8 | 14 | 4.16 | 2.28 | 6.44 | 4.40 | -3.21 | 482 |
| 20261221/09 | 8 | 4 | 4.35 | 2.85 | 7.20 | 4.93 | +0.66 | 460 |
| 20261221/10 | 5 | 0 | 0.34 | 1.62 | 1.95 | 1.77 | +nan | 462 |
| 20261221/10 | 9 | 14 | 3.04 | -3.90 | -0.85 | -2.52 | -1.79 | 518 |
| 20261221/11 | 7 | 0 | 1.91 | 1.46 | 3.37 | 2.29 | +nan | 396 |
| 20261221/12 | 10 | 2 | 2.34 | 3.34 | 5.68 | 4.30 | -1.25 | 256 |
| 20261221/13 | 9 | 3 | 3.13 | -4.73 | -1.61 | -3.43 | -3.00 | 380 |
| 20261221/14 | 10 | 11 | 3.53 | -14.21 | -10.68 | -12.86 | -1.50 | 571 |
| 20261221/15 | 8 | 1 | 2.96 | -3.08 | -0.11 | -1.87 | -12.00 | 528 |
| 20261221/15 | 7 | 0 | 1.42 | 2.65 | 4.07 | 3.24 | +nan | 530 |
| 20261221/16 | 10 | 10 | 3.41 | -8.40 | -4.99 | -7.00 | -1.08 | 443 |
| 20261221/17 | 11 | 0 | 4.23 | -7.47 | -3.24 | -5.67 | +nan | 436 |
| 20261221/18 | 10 | 2 | 2.66 | 3.50 | 6.16 | 4.53 | +1.48 | 324 |
| 20261221/19 | 10 | 8 | 2.70 | -5.70 | -3.00 | -4.56 | -0.85 | 487 |
| 20261221/20 | 10 | 15 | 4.33 | 11.35 | 15.68 | 13.09 | -0.91 | 351 |
| 20261221/23 | 11 | 3 | 4.60 | 51.71 | 56.32 | 53.33 | +0.12 | 214 |
| 20261222/00 | 10 | 7 | 3.76 | -5.48 | -1.72 | -4.08 | +0.19 | 307 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.93 | -17.15 | -13.22 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.41 | -10.20 | -7.79 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.26 | -3.00 | -2.74 |
| Will Microsoft acquire or acquihire an AI lab before 2028? | 1.52 | -3.30 | -1.78 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 3.46 | -1.27 | 2.20 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.58 | 0.00 | 2.58 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.86 | -1.02 | 2.84 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.93 | 2.31 | 4.24 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.36 | 17.27 | 24.63 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 11.17 | 15.69 | 26.87 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.05 | 19.09 | 30.14 |