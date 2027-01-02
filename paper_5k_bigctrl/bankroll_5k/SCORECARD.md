# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 295 (254.2 h of data).
- **Reward:** $2,191.90 (pessimistic $940.77, optimistic $2,980.99).
- **Fill PnL** (marked to mid): $-1,401.24 on 4,921 fills, $85,457 traded.
- **Net:** $790.66, pessimistic $-460.47. That is about $75 per day (pessimistic $-43).
- **Hours with a positive net:** 176 of 295.

- **Open inventory now:** $4,675.10 across 210 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $407.80, pessimistic $-843.33. Inventory at liquidation $4,292.24 against $4,675.10 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +15.81% (pessimistic -9.21%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $138.43 (pessimistic $50.59, optimistic $202.64).
- **Fill PnL** (marked to mid): $-255.49 on 438 fills, $10,811 traded.
- **Net:** $-117.06, pessimistic $-204.89. That is about $-142 per day (pessimistic $-248).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/00 | 16 | 2 | 1.24 | -2.04 | -0.80 | -1.56 | -0.25 | 4,730 |
| 20261231/01 | 16 | 3 | 1.11 | 40.41 | 41.52 | 40.80 | +0.54 | 4,758 |
| 20261231/02 | 18 | 8 | 1.24 | -12.55 | -11.31 | -12.09 | +0.68 | 4,662 |
| 20261231/03 | 16 | 9 | 3.97 | -17.03 | -13.06 | -16.51 | -2.21 | 4,671 |
| 20261231/04 | 18 | 9 | 5.33 | 3.64 | 8.96 | 5.58 | +1.32 | 4,720 |
| 20261231/05 | 16 | 24 | 4.66 | -5.18 | -0.52 | -3.37 | +0.49 | 4,672 |
| 20261231/05 | 17 | 12 | 6.76 | -6.48 | 0.28 | -3.77 | -0.23 | 4,754 |
| 20261231/06 | 18 | 12 | 6.26 | 2.09 | 8.35 | 4.63 | -0.32 | 4,770 |
| 20261231/07 | 17 | 12 | 4.30 | -27.73 | -23.43 | -26.04 | +0.67 | 4,753 |
| 20261231/08 | 18 | 14 | 4.14 | 1.50 | 5.64 | 2.94 | -0.47 | 4,742 |
| 20261231/09 | 21 | 12 | 4.50 | 1.71 | 6.21 | 3.36 | -0.90 | 4,833 |
| 20261231/10 | 20 | 3 | 2.63 | -6.90 | -4.27 | -5.95 | -0.91 | 4,758 |
| 20261231/11 | 19 | 1 | 2.95 | -3.05 | -0.10 | -2.04 | -2.00 | 4,719 |
| 20261231/12 | 18 | 14 | 2.81 | -4.95 | -2.15 | -3.90 | -0.15 | 4,736 |
| 20261231/13 | 20 | 9 | 2.03 | -20.85 | -18.82 | -20.16 | -1.86 | 4,677 |
| 20261231/14 | 16 | 1 | 1.35 | 0.10 | 1.45 | 0.46 | +12.50 | 4,674 |
| 20261231/15 | 21 | 2 | 1.73 | -6.88 | -5.15 | -6.36 | +4.48 | 4,655 |
| 20261231/16 | 18 | 0 | 0.79 | -18.24 | -17.46 | -18.05 | +nan | 4,636 |
| 20261231/16 | 20 | 1 | 1.16 | -0.61 | 0.55 | -0.23 | +0.50 | 4,656 |
| 20261231/17 | 21 | 4 | 2.45 | 16.63 | 19.08 | 17.55 | +1.17 | 4,647 |
| 20261231/18 | 21 | 7 | 3.86 | -5.41 | -1.55 | -3.70 | +1.07 | 4,653 |
| 20261231/19 | 19 | 13 | 4.83 | 4.88 | 9.72 | 6.57 | -0.80 | 4,663 |
| 20261231/20 | 22 | 6 | 4.31 | 27.02 | 31.33 | 28.61 | -0.05 | 4,667 |
| 20261231/21 | 20 | 6 | 6.32 | -52.79 | -46.47 | -50.21 | +0.13 | 4,673 |
| 20261231/21 | 19 | 2 | 1.35 | -1.08 | 0.27 | -0.58 | +0.37 | 4,688 |
| 20261231/22 | 20 | 12 | 5.19 | 12.44 | 17.63 | 14.19 | -0.59 | 4,782 |
| 20261231/23 | 21 | 47 | 14.39 | -19.81 | -5.42 | -14.88 | +2.02 | 4,693 |
| 20270101/00 | 20 | 18 | 8.90 | -2.54 | 6.36 | 0.78 | +0.01 | 4,776 |
| 20270101/01 | 20 | 9 | 3.72 | 7.43 | 11.15 | 8.69 | +0.12 | 4,670 |
| 20270101/02 | 22 | 16 | 3.27 | -56.77 | -53.50 | -55.69 | -1.10 | 4,616 |
| 20270101/03 | 19 | 0 | 0.93 | 0.66 | 1.60 | 1.01 | +nan | 4,617 |
| 20270101/09 | 18 | 1 | 0.25 | -18.40 | -18.14 | -18.32 | -0.50 | 4,590 |
| 20270101/10 | 19 | 12 | 5.20 | 4.39 | 9.60 | 6.19 | +0.05 | 4,582 |
| 20270101/11 | 18 | 5 | 3.79 | -10.28 | -6.49 | -9.26 | +0.69 | 4,624 |
| 20270101/12 | 21 | 1 | 1.61 | 2.98 | 4.58 | 3.55 | +0.75 | 4,620 |
| 20270101/13 | 22 | 9 | 3.70 | -2.66 | 1.04 | -1.44 | -1.44 | 4,588 |
| 20270101/14 | 23 | 11 | 5.16 | -3.53 | 1.63 | -1.70 | +0.55 | 4,567 |
| 20270101/15 | 18 | 6 | 2.21 | 3.66 | 5.87 | 4.50 | -0.22 | 4,583 |
| 20270101/15 | 21 | 8 | 7.08 | 1.91 | 8.98 | 4.42 | +0.05 | 4,588 |
| 20270101/16 | 23 | 14 | 5.13 | -1.24 | 3.89 | 0.74 | -0.99 | 4,540 |
| 20270101/17 | 19 | 15 | 6.57 | -18.01 | -11.43 | -15.63 | +0.91 | 4,577 |
| 20270101/18 | 23 | 32 | 11.28 | 4.26 | 15.54 | 8.66 | +0.23 | 4,555 |
| 20270101/19 | 21 | 26 | 8.65 | -13.50 | -4.85 | -10.21 | +0.24 | 4,694 |
| 20270101/20 | 21 | 19 | 5.97 | -44.50 | -38.54 | -42.39 | -0.26 | 4,669 |
| 20270101/20 | 21 | 11 | 2.36 | -3.56 | -1.20 | -2.76 | -0.17 | 4,540 |
| 20270101/21 | 22 | 74 | 14.54 | 62.99 | 77.53 | 68.61 | -0.17 | 4,651 |
| 20270101/22 | 22 | 77 | 7.98 | -114.02 | -106.04 | -111.18 | -1.14 | 4,538 |
| 20270101/23 | 17 | 13 | 9.20 | -46.32 | -37.12 | -42.21 | -1.65 | 4,675 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.93 | -224.57 | -135.64 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.07 | -130.71 | -116.64 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| US x Iran effective ceasefire continues through January 3, 2027? | 9.04 | -56.99 | -47.95 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 14.70 | -60.84 | -46.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 32.38 | 28.97 | 61.36 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will 4 Jensen Huang affairs be reported by December 31? | 27.70 | 42.27 | 69.97 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 25.36 | 54.75 | 80.11 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |