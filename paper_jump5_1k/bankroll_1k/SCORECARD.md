# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 294 (252.9 h of data).
- **Reward:** $404.16 (pessimistic $168.50, optimistic $557.25).
- **Fill PnL** (marked to mid): $-255.00 on 982 fills, $17,494 traded.
- **Net:** $149.16, pessimistic $-86.50. That is about $14 per day (pessimistic $-8).
- **Hours with a positive net:** 170 of 294.

- **Open inventory now:** $955.61 across 39 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $125.57, pessimistic $-110.09. Inventory at liquidation $932.02 against $955.61 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +14.92% (pessimistic -8.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $3.86 (pessimistic $1.19, optimistic $4.95).
- **Fill PnL** (marked to mid): $-12.34 on 12 fills, $338 traded.
- **Net:** $-8.48, pessimistic $-11.15. That is about $-10 per day (pessimistic $-13).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/06 | 6 | 0 | 0.06 | -2.77 | -2.71 | -2.74 | +nan | 998 |
| 20261229/07 | 6 | 1 | 0.18 | 3.86 | 4.05 | 3.92 | +0.50 | 970 |
| 20261229/08 | 6 | 0 | 0.16 | -5.84 | -5.68 | -5.79 | +nan | 964 |
| 20261229/09 | 6 | 0 | 0.11 | 1.90 | 2.00 | 1.94 | +nan | 966 |
| 20261229/10 | 6 | 0 | 0.10 | -0.16 | -0.05 | -0.11 | +nan | 966 |
| 20261229/11 | 6 | 0 | 0.04 | 4.42 | 4.46 | 4.44 | +nan | 971 |
| 20261229/18 | 5 | 0 | 0.50 | 15.10 | 15.59 | 15.30 | +nan | 986 |
| 20261229/19 | 4 | 0 | 0.10 | 0.05 | 0.14 | 0.08 | +nan | 986 |
| 20261229/20 | 5 | 1 | 0.15 | -5.42 | -5.27 | -5.37 | +0.50 | 976 |
| 20261229/21 | 5 | 0 | 0.10 | -1.27 | -1.17 | -1.24 | +nan | 975 |
| 20261229/22 | 5 | 0 | 0.09 | 3.28 | 3.37 | 3.32 | +nan | 978 |
| 20261229/23 | 5 | 0 | 0.13 | 3.79 | 3.92 | 3.85 | +nan | 982 |
| 20261229/23 | 5 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 982 |
| 20261230/00 | 5 | 0 | 0.09 | 1.80 | 1.89 | 1.84 | +nan | 983 |
| 20261230/01 | 5 | 2 | 0.19 | 4.53 | 4.73 | 4.61 | +0.59 | 980 |
| 20261230/02 | 5 | 0 | 0.12 | 0.11 | 0.23 | 0.16 | +nan | 980 |
| 20261230/03 | 6 | 0 | 0.15 | 3.38 | 3.53 | 3.44 | +nan | 983 |
| 20261230/04 | 6 | 1 | 0.15 | 1.80 | 1.96 | 1.86 | +0.50 | 985 |
| 20261230/04 | 6 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 985 |
| 20261230/05 | 6 | 0 | 0.25 | 6.54 | 6.79 | 6.63 | +nan | 992 |
| 20261230/06 | 6 | 0 | 0.24 | 0.34 | 0.58 | 0.44 | +nan | 992 |
| 20261230/07 | 6 | 0 | 0.22 | 4.16 | 4.39 | 4.26 | +nan | 996 |
| 20261230/08 | 6 | 0 | 0.32 | -10.36 | -10.04 | -10.26 | +nan | 986 |
| 20261230/09 | 6 | 0 | 0.21 | -3.55 | -3.33 | -3.48 | +nan | 982 |
| 20261230/10 | 6 | 0 | 0.09 | -5.24 | -5.15 | -5.21 | +nan | 977 |
| 20261230/10 | 6 | 0 | 0.09 | 0.00 | 0.09 | 0.03 | +nan | 977 |
| 20261230/11 | 7 | 0 | 0.13 | -5.12 | -4.99 | -5.08 | +nan | 972 |
| 20261230/12 | 7 | 0 | 0.61 | -4.50 | -3.89 | -4.30 | +nan | 967 |
| 20261230/13 | 6 | 0 | 0.40 | -1.63 | -1.24 | -1.52 | +nan | 966 |
| 20261230/14 | 6 | 1 | 0.14 | 0.50 | 0.64 | 0.55 | +0.50 | 933 |
| 20261230/15 | 5 | 4 | 0.14 | -0.03 | 0.11 | 0.02 | -0.19 | 960 |
| 20261230/15 | 5 | 0 | 0.05 | -6.67 | -6.63 | -6.66 | +nan | 953 |
| 20261230/16 | 5 | 1 | 0.22 | 3.35 | 3.56 | 3.42 | +0.00 | 918 |
| 20261230/17 | 5 | 1 | 0.30 | 0.43 | 0.72 | 0.52 | -1.50 | 922 |
| 20261230/18 | 5 | 0 | 0.26 | -1.05 | -0.79 | -0.98 | +nan | 921 |
| 20261230/19 | 5 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 921 |
| 20261230/20 | 5 | 2 | 0.22 | 1.77 | 1.98 | 1.83 | +1.00 | 926 |
| 20261230/21 | 5 | 0 | 0.11 | -0.29 | -0.18 | -0.26 | +nan | 926 |
| 20261231/00 | 5 | 0 | 0.18 | 1.52 | 1.70 | 1.56 | +nan | 927 |
| 20261231/01 | 5 | 0 | 0.09 | -0.11 | -0.02 | -0.09 | +nan | 927 |
| 20261231/02 | 5 | 0 | 0.09 | -0.73 | -0.64 | -0.70 | +nan | 926 |
| 20261231/03 | 5 | 0 | 0.12 | -0.84 | -0.72 | -0.81 | +nan | 926 |
| 20261231/04 | 5 | 1 | 0.20 | 0.54 | 0.73 | 0.58 | +0.50 | 915 |
| 20261231/05 | 4 | 0 | 0.00 | -1.51 | -1.51 | -1.51 | +nan | 913 |
| 20261231/05 | 4 | 0 | 0.03 | 0.56 | 0.59 | 0.57 | +nan | 914 |
| 20261231/06 | 4 | 0 | 0.06 | 0.11 | 0.17 | 0.13 | +nan | 914 |
| 20261231/07 | 4 | 1 | 0.12 | -0.42 | -0.30 | -0.37 | +0.50 | 959 |
| 20261231/08 | 4 | 1 | 0.20 | 7.04 | 7.24 | 7.11 | +0.50 | 956 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 6.49 | -59.98 | -53.49 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -26.52 | -19.23 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 4.62 | -20.88 | -16.26 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Will PPI YoY be 5.2% or less in December? | 9.75 | -24.05 | -14.31 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 6.33 | -16.91 | -10.58 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 14.82 | 2.63 | 17.44 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 24.73 | -2.05 | 22.69 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.06 | 16.58 | 25.64 |
| O/U 7.5 Rounds | 12.56 | 17.10 | 29.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 27.62 | 7.76 | 35.39 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 8.69 | 39.80 | 48.49 |