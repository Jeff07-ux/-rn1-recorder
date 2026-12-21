# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 76 (64.9 h of data).
- **Reward:** $836.31 (pessimistic $377.54, optimistic $1,220.54).
- **Fill PnL** (marked to mid): $-521.37 on 1,042 fills, $18,140 traded.
- **Net:** $314.93, pessimistic $-143.83. That is about $116 per day (pessimistic $-53).
- **Hours with a positive net:** 46 of 76.

- **Open inventory now:** $4,084.66 across 93 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-8.06, pessimistic $-466.82. Inventory at liquidation $3,761.67 against $4,084.66 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +6.30% (pessimistic -2.88%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $3,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $163.28 (pessimistic $72.53, optimistic $246.28).
- **Fill PnL** (marked to mid): $-103.85 on 258 fills, $4,523 traded.
- **Net:** $59.43, pessimistic $-31.32. That is about $70 per day (pessimistic $-37).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/20 | 35 | 2 | 13.30 | 33.67 | 46.98 | 40.29 | +0.18 | 2,989 |
| 20261219/21 | 37 | 4 | 9.77 | 8.78 | 18.55 | 13.23 | +0.39 | 3,037 |
| 20261219/21 | 29 | 7 | 5.38 | 5.69 | 11.07 | 8.07 | -4.53 | 3,055 |
| 20261219/22 | 39 | 7 | 13.93 | -27.04 | -13.12 | -20.34 | -11.60 | 3,015 |
| 20261219/23 | 36 | 1 | 10.43 | -5.40 | 5.02 | -0.55 | +0.50 | 3,022 |
| 20261220/00 | 38 | 10 | 10.26 | -20.70 | -10.44 | -15.90 | -0.92 | 3,179 |
| 20261220/01 | 39 | 17 | 12.26 | 2.51 | 14.77 | 8.05 | -5.88 | 3,231 |
| 20261220/02 | 38 | 25 | 11.47 | 4.96 | 16.43 | 9.90 | -6.16 | 3,270 |
| 20261220/02 | 34 | 0 | 0.08 | -6.91 | -6.83 | -6.88 | +nan | 3,264 |
| 20261220/03 | 39 | 11 | 8.45 | -11.84 | -3.38 | -8.28 | -3.08 | 3,266 |
| 20261220/04 | 35 | 16 | 7.99 | -19.73 | -11.74 | -15.89 | -2.57 | 3,436 |
| 20261220/05 | 43 | 18 | 9.23 | 4.07 | 13.29 | 8.16 | -1.50 | 3,384 |
| 20261220/06 | 39 | 30 | 9.16 | 5.26 | 14.42 | 9.37 | -2.41 | 3,435 |
| 20261220/07 | 39 | 5 | 7.07 | -11.01 | -3.94 | -8.00 | -1.50 | 3,475 |
| 20261220/08 | 34 | 7 | 2.79 | -3.70 | -0.91 | -2.56 | -4.12 | 3,508 |
| 20261220/08 | 34 | 6 | 3.94 | 28.68 | 32.62 | 30.40 | -4.57 | 3,593 |
| 20261220/09 | 35 | 8 | 14.21 | -14.14 | 0.07 | -7.85 | -1.41 | 3,551 |
| 20261220/10 | 40 | 6 | 19.17 | 14.71 | 33.87 | 22.86 | -0.77 | 3,484 |
| 20261220/11 | 39 | 14 | 15.90 | -10.26 | 5.64 | -4.18 | -1.54 | 3,622 |
| 20261220/12 | 34 | 20 | 11.09 | -45.11 | -34.02 | -39.71 | -4.86 | 3,711 |
| 20261220/13 | 38 | 14 | 7.20 | 2.52 | 9.72 | 5.48 | -5.05 | 3,813 |
| 20261220/17 | 31 | 1 | 1.14 | 3.31 | 4.45 | 3.79 | +0.00 | 3,815 |
| 20261220/18 | 33 | 13 | 6.65 | -35.90 | -29.25 | -33.16 | -5.60 | 3,810 |
| 20261220/19 | 26 | 1 | 8.90 | 14.40 | 23.30 | 18.09 | -0.50 | 3,830 |
| 20261220/20 | 34 | 6 | 11.59 | -25.24 | -13.65 | -19.36 | -1.88 | 3,825 |
| 20261220/21 | 33 | 10 | 6.21 | 6.27 | 12.48 | 8.97 | +0.51 | 3,862 |
| 20261220/22 | 37 | 16 | 10.49 | 13.10 | 23.58 | 17.91 | -4.29 | 3,841 |
| 20261220/23 | 30 | 1 | 3.23 | -3.78 | -0.55 | -2.31 | +2.50 | 3,848 |
| 20261220/23 | 33 | 18 | 8.13 | 25.69 | 33.82 | 29.52 | -1.96 | 3,961 |
| 20261221/00 | 36 | 7 | 10.97 | -2.20 | 8.77 | 2.11 | -3.81 | 4,008 |
| 20261221/01 | 36 | 18 | 12.48 | 3.95 | 16.43 | 9.36 | -0.89 | 3,940 |
| 20261221/02 | 39 | 11 | 8.22 | -3.81 | 4.41 | -0.52 | -0.14 | 4,054 |
| 20261221/03 | 37 | 23 | 7.03 | -17.09 | -10.07 | -14.05 | -4.87 | 4,138 |
| 20261221/04 | 37 | 19 | 6.39 | 19.15 | 25.54 | 22.07 | -2.55 | 4,032 |
| 20261221/04 | 38 | 4 | 3.22 | -2.67 | 0.55 | -1.29 | +0.59 | 4,040 |
| 20261221/05 | 36 | 15 | 9.40 | 17.83 | 27.23 | 21.98 | -1.40 | 4,043 |
| 20261221/06 | 38 | 24 | 10.76 | -71.37 | -60.61 | -66.21 | -3.81 | 4,255 |
| 20261221/07 | 33 | 17 | 9.76 | -2.92 | 6.84 | 1.67 | -3.51 | 4,194 |
| 20261221/08 | 35 | 16 | 9.03 | -36.41 | -27.38 | -32.26 | -3.44 | 4,357 |
| 20261221/09 | 30 | 5 | 7.47 | -13.72 | -6.25 | -10.25 | -1.48 | 4,424 |
| 20261221/10 | 26 | 0 | 0.52 | 0.37 | 0.90 | 0.59 | +nan | 4,424 |
| 20261221/10 | 34 | 17 | 5.05 | 51.70 | 56.76 | 53.89 | -1.33 | 4,486 |
| 20261221/11 | 32 | 2 | 2.97 | -13.59 | -10.62 | -12.33 | +0.10 | 4,423 |
| 20261221/12 | 34 | 3 | 5.63 | 3.09 | 8.72 | 5.42 | -0.83 | 4,230 |
| 20261221/13 | 30 | 10 | 4.71 | -14.08 | -9.37 | -12.11 | -3.64 | 4,254 |
| 20261221/14 | 31 | 4 | 4.77 | -14.80 | -10.03 | -12.93 | -2.97 | 4,157 |
| 20261221/15 | 33 | 6 | 3.00 | -21.11 | -18.10 | -19.85 | -11.83 | 4,102 |
| 20261221/15 | 30 | 6 | 2.28 | -2.24 | 0.04 | -1.36 | -3.08 | 4,085 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -45.20 | -35.24 |
| Taylor Swift pregnant by June 30, 2027? | 7.35 | -34.45 | -27.10 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.48 | -32.00 | -24.52 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 5.69 | -29.33 | -23.64 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 3.77 | -27.27 | -23.50 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 8.00 | -26.57 | -18.57 |
| Democratic 2028 presidential odds 66-68% on December 25? | 2.29 | -16.38 | -14.09 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.00 | -16.50 | -13.50 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 20.44 | 1.03 | 21.48 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 23.78 | -1.90 | 21.88 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 18.11 | 5.28 | 23.39 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 10.35 | 14.31 | 24.66 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 10.46 | 19.25 | 29.70 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |