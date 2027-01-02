# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 333 (286.7 h of data).
- **Reward:** $408.75 (pessimistic $170.09, optimistic $564.33).
- **Fill PnL** (marked to mid): $-262.30 on 998 fills, $17,905 traded.
- **Net:** $146.45, pessimistic $-92.21. That is about $12 per day (pessimistic $-8).
- **Hours with a positive net:** 198 of 333.

- **Open inventory now:** $937.80 across 39 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $123.61, pessimistic $-115.05. Inventory at liquidation $914.96 against $937.80 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +14.64% (pessimistic -9.22%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $2.73 (pessimistic $0.92, optimistic $3.98).
- **Fill PnL** (marked to mid): $-6.06 on 4 fills, $149 traded.
- **Net:** $-3.33, pessimistic $-5.14. That is about $-4 per day (pessimistic $-6).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/01 | 5 | 0 | 0.09 | -0.11 | -0.02 | -0.09 | +nan | 927 |
| 20261231/02 | 5 | 0 | 0.09 | -0.73 | -0.64 | -0.70 | +nan | 926 |
| 20261231/03 | 5 | 0 | 0.12 | -0.84 | -0.72 | -0.81 | +nan | 926 |
| 20261231/04 | 5 | 1 | 0.20 | 0.54 | 0.73 | 0.58 | +0.50 | 915 |
| 20261231/05 | 4 | 0 | 0.00 | -1.51 | -1.51 | -1.51 | +nan | 913 |
| 20261231/05 | 4 | 0 | 0.03 | 0.56 | 0.59 | 0.57 | +nan | 914 |
| 20261231/06 | 4 | 0 | 0.06 | 0.11 | 0.17 | 0.13 | +nan | 914 |
| 20261231/07 | 4 | 1 | 0.12 | -0.42 | -0.30 | -0.37 | +0.50 | 959 |
| 20261231/08 | 4 | 1 | 0.20 | 7.04 | 7.24 | 7.11 | +0.50 | 956 |
| 20261231/09 | 4 | 4 | 0.16 | -2.32 | -2.16 | -2.27 | -2.50 | 924 |
| 20261231/10 | 4 | 3 | 0.13 | 1.25 | 1.38 | 1.30 | -0.50 | 974 |
| 20261231/11 | 4 | 0 | 0.12 | 0.28 | 0.40 | 0.32 | +nan | 975 |
| 20261231/12 | 3 | 3 | 0.14 | 1.97 | 2.11 | 2.02 | -0.10 | 944 |
| 20261231/13 | 3 | 2 | 0.21 | -1.94 | -1.73 | -1.86 | -0.50 | 934 |
| 20261231/14 | 3 | 0 | 0.21 | 0.76 | 0.97 | 0.84 | +nan | 935 |
| 20261231/15 | 3 | 0 | 0.13 | 0.39 | 0.52 | 0.43 | +nan | 936 |
| 20261231/16 | 3 | 0 | 0.12 | 0.78 | 0.90 | 0.82 | +nan | 936 |
| 20261231/16 | 3 | 0 | 0.07 | 0.00 | 0.07 | 0.03 | +nan | 936 |
| 20261231/17 | 3 | 0 | 0.14 | -0.39 | -0.24 | -0.33 | +nan | 936 |
| 20261231/18 | 3 | 0 | 0.09 | -0.39 | -0.30 | -0.36 | +nan | 936 |
| 20261231/19 | 4 | 0 | 0.06 | -0.00 | 0.06 | 0.02 | +nan | 936 |
| 20261231/20 | 5 | 0 | 0.09 | -1.51 | -1.42 | -1.48 | +nan | 934 |
| 20261231/21 | 4 | 0 | 0.18 | 0.27 | 0.45 | 0.34 | +nan | 934 |
| 20261231/21 | 4 | 0 | 0.02 | -0.39 | -0.37 | -0.38 | +nan | 934 |
| 20261231/22 | 4 | 0 | 0.31 | -0.00 | 0.31 | 0.14 | +nan | 934 |
| 20261231/23 | 3 | 0 | 0.07 | -0.00 | 0.07 | 0.03 | +nan | 934 |
| 20270101/00 | 3 | 0 | 0.07 | 0.00 | 0.07 | 0.02 | +nan | 934 |
| 20270101/01 | 3 | 0 | 0.05 | -0.00 | 0.05 | 0.01 | +nan | 934 |
| 20270101/02 | 3 | 0 | 0.09 | 0.78 | 0.87 | 0.81 | +nan | 935 |
| 20270101/03 | 3 | 0 | 0.03 | -0.78 | -0.74 | -0.76 | +nan | 934 |
| 20270101/09 | 3 | 0 | 0.01 | 1.55 | 1.56 | 1.55 | +nan | 935 |
| 20270101/10 | 3 | 3 | 0.12 | 2.60 | 2.72 | 2.64 | -2.02 | 916 |
| 20270101/11 | 3 | 1 | 0.34 | -0.04 | 0.30 | 0.07 | +0.50 | 948 |
| 20270101/12 | 4 | 0 | 0.27 | 0.00 | 0.27 | 0.09 | +nan | 948 |
| 20270101/13 | 4 | 0 | 0.16 | -3.21 | -3.05 | -3.16 | +nan | 945 |
| 20270101/14 | 4 | 0 | 0.10 | 0.51 | 0.61 | 0.54 | +nan | 945 |
| 20270101/15 | 3 | 0 | 0.02 | -0.00 | 0.02 | 0.01 | +nan | 945 |
| 20270101/15 | 3 | 0 | 0.12 | -0.46 | -0.34 | -0.42 | +nan | 945 |
| 20270101/16 | 3 | 0 | 0.08 | 0.00 | 0.08 | 0.03 | +nan | 945 |
| 20270101/17 | 4 | 0 | 0.07 | -0.01 | 0.06 | 0.02 | +nan | 945 |
| 20270101/18 | 4 | 0 | 0.11 | 2.76 | 2.87 | 2.80 | +nan | 948 |
| 20270101/19 | 3 | 0 | 0.06 | -0.00 | 0.06 | 0.02 | +nan | 948 |
| 20270101/20 | 5 | 0 | 0.14 | 0.04 | 0.18 | 0.09 | +nan | 948 |
| 20270101/20 | 5 | 0 | 0.05 | 0.10 | 0.15 | 0.12 | +nan | 948 |
| 20270101/21 | 5 | 0 | 0.09 | -0.04 | 0.05 | -0.01 | +nan | 948 |
| 20270101/22 | 5 | 0 | 0.12 | -0.00 | 0.12 | 0.04 | +nan | 948 |
| 20270101/23 | 4 | 0 | 0.17 | -2.78 | -2.61 | -2.73 | +nan | 945 |
| 20270102/00 | 4 | 0 | 0.07 | -7.08 | -7.01 | -7.06 | +nan | 938 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 6.49 | -59.98 | -53.49 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -26.52 | -19.23 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 4.62 | -20.88 | -16.26 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Will PPI YoY be 5.2% or less in December? | 9.75 | -24.06 | -14.31 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 6.33 | -16.91 | -10.58 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 18.42 | 2.29 | 20.71 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 24.73 | -2.05 | 22.69 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.06 | 16.58 | 25.64 |
| O/U 7.5 Rounds | 12.56 | 17.10 | 29.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 27.62 | 7.76 | 35.39 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 8.69 | 39.80 | 48.49 |