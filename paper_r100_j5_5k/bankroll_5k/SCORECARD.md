# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 236 (202.9 h of data).
- **Reward:** $1,529.57 (pessimistic $617.51, optimistic $2,257.40).
- **Fill PnL** (marked to mid): $-700.90 on 3,628 fills, $82,287 traded.
- **Net:** $828.67, pessimistic $-83.40. That is about $98 per day (pessimistic $-10).
- **Hours with a positive net:** 147 of 236.

- **Open inventory now:** $3,896.91 across 153 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $667.31, pessimistic $-244.76. Inventory at liquidation $3,735.55 against $3,896.91 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +16.57% (pessimistic -1.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 56 markets with about $6,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $189.80 (pessimistic $74.67, optimistic $268.25).
- **Fill PnL** (marked to mid): $94.38 on 503 fills, $11,618 traded.
- **Net:** $284.19, pessimistic $169.06. That is about $334 per day (pessimistic $199).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/00 | 49 | 1 | 2.87 | -11.51 | -8.64 | -10.90 | +1.50 | 4,306 |
| 20261227/01 | 48 | 6 | 4.14 | 0.64 | 4.78 | 1.52 | -0.12 | 4,204 |
| 20261227/02 | 48 | 14 | 4.20 | 31.90 | 36.09 | 33.63 | -0.12 | 3,948 |
| 20261227/03 | 50 | 10 | 3.43 | -25.45 | -22.02 | -24.03 | -0.33 | 4,042 |
| 20261227/04 | 49 | 11 | 1.66 | -9.69 | -8.04 | -9.08 | -1.03 | 3,976 |
| 20261227/04 | 47 | 0 | 0.95 | 6.46 | 7.42 | 6.83 | +nan | 3,983 |
| 20261227/05 | 51 | 11 | 2.37 | 14.48 | 16.84 | 15.38 | +0.10 | 3,865 |
| 20261227/06 | 51 | 6 | 2.78 | 0.98 | 3.76 | 2.08 | -0.75 | 3,890 |
| 20261227/07 | 50 | 5 | 2.10 | -2.08 | 0.02 | -1.32 | -0.21 | 3,857 |
| 20261227/08 | 52 | 8 | 2.60 | 7.08 | 9.68 | 7.82 | -2.25 | 3,794 |
| 20261227/09 | 49 | 4 | 2.25 | -11.99 | -9.74 | -11.16 | -1.67 | 3,814 |
| 20261227/09 | 46 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 3,814 |
| 20261227/10 | 53 | 13 | 2.29 | 2.15 | 4.45 | 2.97 | -3.31 | 3,851 |
| 20261227/11 | 53 | 19 | 4.76 | -7.10 | -2.34 | -5.28 | -0.39 | 3,884 |
| 20261227/12 | 55 | 38 | 12.70 | 16.60 | 29.31 | 21.47 | +0.34 | 3,949 |
| 20261227/13 | 56 | 27 | 7.49 | 21.21 | 28.69 | 23.92 | +0.46 | 4,015 |
| 20261227/14 | 56 | 32 | 10.72 | 14.61 | 25.33 | 18.79 | -0.10 | 4,056 |
| 20261227/15 | 54 | 29 | 9.19 | 31.42 | 40.62 | 35.99 | -1.72 | 3,966 |
| 20261227/15 | 54 | 35 | 8.82 | -41.05 | -32.23 | -37.13 | +0.31 | 3,822 |
| 20261227/16 | 58 | 31 | 13.61 | 23.03 | 36.64 | 28.81 | -0.75 | 3,744 |
| 20261227/17 | 57 | 20 | 8.17 | -3.83 | 4.34 | -0.04 | -1.24 | 3,835 |
| 20261227/18 | 59 | 62 | 10.95 | 9.38 | 20.33 | 13.90 | -1.86 | 3,715 |
| 20261227/19 | 57 | 45 | 8.95 | -41.48 | -32.53 | -38.12 | -1.76 | 3,722 |
| 20261227/20 | 54 | 10 | 3.90 | 6.81 | 10.71 | 8.29 | +0.03 | 3,714 |
| 20261227/20 | 51 | 1 | 0.66 | 0.80 | 1.46 | 1.04 | +3.00 | 3,711 |
| 20261227/21 | 51 | 10 | 3.91 | 4.36 | 8.28 | 5.72 | +0.56 | 3,669 |
| 20261227/22 | 56 | 13 | 3.78 | 2.98 | 6.76 | 4.38 | -1.39 | 3,798 |
| 20261227/23 | 56 | 21 | 3.44 | -20.51 | -17.06 | -19.14 | -0.94 | 3,915 |
| 20261228/00 | 53 | 24 | 4.01 | 2.78 | 6.79 | 4.20 | -0.54 | 3,754 |
| 20261228/01 | 52 | 10 | 2.85 | 5.35 | 8.21 | 6.44 | +0.81 | 3,568 |
| 20261228/02 | 51 | 4 | 0.74 | 4.83 | 5.57 | 5.12 | -0.69 | 3,571 |
| 20261228/08 | 52 | 39 | 8.97 | 31.72 | 40.69 | 34.89 | -0.38 | 3,337 |
| 20261228/09 | 52 | 24 | 8.77 | 5.18 | 13.94 | 8.16 | -0.01 | 3,323 |
| 20261228/10 | 54 | 37 | 9.33 | -0.34 | 8.99 | 2.94 | +0.11 | 3,807 |
| 20261228/11 | 56 | 31 | 20.48 | 0.49 | 20.98 | 8.29 | -0.74 | 4,002 |
| 20261228/12 | 55 | 20 | 10.88 | 25.95 | 36.83 | 30.28 | +0.00 | 3,827 |
| 20261228/13 | 58 | 15 | 4.80 | 35.61 | 40.41 | 37.06 | +1.15 | 3,666 |
| 20261228/13 | 54 | 4 | 1.08 | 3.54 | 4.62 | 3.98 | -2.41 | 3,577 |
| 20261228/14 | 55 | 25 | 3.26 | -11.84 | -8.57 | -10.69 | -0.85 | 3,543 |
| 20261228/15 | 56 | 49 | 3.60 | 60.09 | 63.70 | 61.44 | -0.99 | 3,631 |
| 20261228/16 | 58 | 27 | 6.49 | -36.09 | -29.60 | -33.26 | +2.18 | 3,758 |
| 20261228/17 | 62 | 18 | 15.14 | -8.85 | 6.29 | -2.63 | -2.65 | 3,751 |
| 20261228/18 | 68 | 27 | 17.90 | -0.55 | 17.34 | 7.43 | -1.82 | 3,583 |
| 20261228/19 | 66 | 1 | 2.67 | 6.51 | 9.17 | 7.65 | -2.50 | 3,582 |
| 20261228/19 | 67 | 38 | 18.43 | 3.71 | 22.14 | 11.54 | -0.32 | 3,699 |
| 20261228/20 | 64 | 16 | 14.27 | -3.20 | 11.08 | 2.89 | -1.13 | 3,880 |
| 20261228/21 | 64 | 22 | 12.53 | -32.40 | -19.87 | -27.75 | -2.95 | 3,902 |
| 20261228/22 | 56 | 27 | 11.80 | 14.26 | 26.06 | 19.09 | +0.30 | 3,897 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -62.47 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.43 | -51.55 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.45 | -42.40 | -38.95 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -46.68 | -32.28 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 10.79 | -42.70 | -31.91 |
| Will Jake Paul win by decision? | 7.42 | 36.63 | 44.05 |
| Will Paul vs. Doumbe go the distance? | 4.13 | 41.45 | 45.59 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 27.62 | 48.91 | 76.53 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |
| Will 4 Jensen Huang affairs be reported by December 31? | 28.71 | 56.82 | 85.53 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 38.18 | 59.54 | 97.73 |