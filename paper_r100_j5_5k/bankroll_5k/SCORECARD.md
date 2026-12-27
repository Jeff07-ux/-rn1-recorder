# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 207 (177.6 h of data).
- **Reward:** $1,294.20 (pessimistic $523.91, optimistic $1,933.86).
- **Fill PnL** (marked to mid): $-789.19 on 2,957 fills, $67,829 traded.
- **Net:** $505.00, pessimistic $-265.29. That is about $68 per day (pessimistic $-36).
- **Hours with a positive net:** 123 of 207.

- **Open inventory now:** $3,822.47 across 131 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $339.62, pessimistic $-430.67. Inventory at liquidation $3,657.09 against $3,822.47 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +10.10% (pessimistic -5.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 54 markets with about $6,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $100.56 (pessimistic $39.28, optimistic $135.75).
- **Fill PnL** (marked to mid): $46.85 on 321 fills, $7,625 traded.
- **Net:** $147.41, pessimistic $86.13. That is about $171 per day (pessimistic $100).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/21 | 48 | 12 | 6.44 | -32.51 | -26.07 | -29.87 | -3.35 | 3,895 |
| 20261225/22 | 47 | 41 | 4.93 | -18.96 | -14.03 | -17.01 | -0.07 | 3,758 |
| 20261225/22 | 43 | 10 | 1.18 | 3.79 | 4.96 | 4.24 | +0.36 | 3,776 |
| 20261225/23 | 45 | 19 | 6.78 | 13.26 | 20.04 | 16.08 | +0.20 | 3,726 |
| 20261226/00 | 46 | 47 | 6.26 | 1.68 | 7.94 | 3.92 | -0.95 | 3,614 |
| 20261226/01 | 50 | 29 | 9.38 | -18.78 | -9.40 | -14.86 | -0.16 | 3,560 |
| 20261226/02 | 44 | 24 | 5.52 | 7.29 | 12.80 | 9.57 | -0.59 | 3,665 |
| 20261226/03 | 49 | 48 | 8.39 | 16.05 | 24.45 | 19.52 | -0.21 | 3,998 |
| 20261226/04 | 47 | 7 | 2.01 | 3.25 | 5.26 | 4.07 | -1.80 | 3,896 |
| 20261226/04 | 47 | 21 | 5.98 | -22.43 | -16.45 | -20.02 | -1.70 | 3,841 |
| 20261226/05 | 48 | 21 | 7.29 | 22.52 | 29.80 | 25.61 | -0.78 | 3,636 |
| 20261226/06 | 50 | 17 | 6.07 | -5.63 | 0.44 | -3.20 | -1.71 | 3,805 |
| 20261226/07 | 45 | 53 | 8.69 | -14.56 | -5.88 | -11.12 | -0.51 | 3,828 |
| 20261226/08 | 47 | 49 | 5.75 | -10.71 | -4.97 | -8.51 | +0.29 | 3,846 |
| 20261226/09 | 45 | 45 | 4.55 | 26.02 | 30.56 | 27.73 | +0.00 | 3,769 |
| 20261226/09 | 46 | 12 | 1.52 | 5.43 | 6.95 | 5.98 | +0.35 | 3,902 |
| 20261226/10 | 44 | 20 | 3.44 | -13.61 | -10.17 | -12.34 | -0.39 | 3,767 |
| 20261226/11 | 48 | 10 | 3.47 | 12.78 | 16.25 | 14.17 | -0.12 | 3,889 |
| 20261226/12 | 47 | 5 | 4.09 | -14.05 | -9.96 | -12.50 | -1.52 | 4,025 |
| 20261226/13 | 44 | 22 | 6.84 | 3.91 | 10.75 | 6.56 | -1.42 | 3,972 |
| 20261226/14 | 48 | 10 | 4.58 | 2.75 | 7.33 | 4.46 | +0.42 | 3,980 |
| 20261226/15 | 43 | 0 | 0.57 | 4.16 | 4.72 | 4.36 | +nan | 3,984 |
| 20261226/15 | 46 | 9 | 3.17 | -4.38 | -1.22 | -3.02 | -0.73 | 3,963 |
| 20261226/16 | 48 | 15 | 4.06 | 19.63 | 23.69 | 21.53 | -1.23 | 4,076 |
| 20261226/17 | 48 | 2 | 5.16 | 9.21 | 14.37 | 11.63 | -0.50 | 4,030 |
| 20261226/18 | 47 | 15 | 3.78 | -14.31 | -10.53 | -12.87 | -0.91 | 4,038 |
| 20261226/19 | 48 | 23 | 2.91 | -0.53 | 2.38 | 0.79 | -0.47 | 4,242 |
| 20261226/20 | 48 | 4 | 1.63 | 1.40 | 3.03 | 2.00 | +0.15 | 4,293 |
| 20261226/23 | 51 | 8 | 1.71 | 12.42 | 14.12 | 13.07 | +0.49 | 4,356 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.44 | -51.55 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -60.17 | -50.68 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.45 | -42.40 | -38.95 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -46.68 | -32.28 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 10.79 | -42.70 | -31.91 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 28.18 | 16.22 | 44.40 |
| Will Paul vs. Doumbe go the distance? | 4.13 | 41.45 | 45.59 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 21.48 | 38.01 | 59.49 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.83 | 44.12 | 61.95 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |
| Will 4 Jensen Huang affairs be reported by December 31? | 27.03 | 62.58 | 89.61 |