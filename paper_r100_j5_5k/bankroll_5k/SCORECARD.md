# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 253 (217.4 h of data).
- **Reward:** $1,642.69 (pessimistic $660.94, optimistic $2,421.40).
- **Fill PnL** (marked to mid): $-792.23 on 3,855 fills, $86,929 traded.
- **Net:** $850.46, pessimistic $-131.29. That is about $94 per day (pessimistic $-14).
- **Hours with a positive net:** 157 of 253.

- **Open inventory now:** $4,178.55 across 167 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $672.42, pessimistic $-309.33. Inventory at liquidation $4,000.51 against $4,178.55 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +17.01% (pessimistic -2.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 51 markets with about $5,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $205.85 (pessimistic $82.17, optimistic $294.51).
- **Fill PnL** (marked to mid): $-111.85 on 376 fills, $7,454 traded.
- **Net:** $94.00, pessimistic $-29.68. That is about $110 per day (pessimistic $-35).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261228/23 | 55 | 43 | 10.29 | -9.98 | 0.31 | -5.68 | -1.78 | 3,788 |
| 20261229/00 | 54 | 14 | 6.45 | 9.14 | 15.59 | 11.53 | -0.01 | 3,886 |
| 20261229/00 | 51 | 5 | 3.44 | -5.21 | -1.77 | -3.85 | -1.47 | 3,887 |
| 20261229/01 | 52 | 19 | 7.36 | -1.97 | 5.39 | 0.86 | -1.87 | 3,975 |
| 20261229/02 | 52 | 18 | 4.74 | 3.77 | 8.52 | 5.50 | -1.29 | 3,872 |
| 20261229/03 | 53 | 18 | 11.60 | 8.77 | 20.38 | 12.98 | -0.11 | 3,909 |
| 20261229/04 | 53 | 39 | 31.18 | 10.78 | 41.96 | 23.31 | -0.40 | 4,022 |
| 20261229/05 | 55 | 9 | 6.80 | -22.81 | -16.01 | -20.17 | -2.77 | 4,116 |
| 20261229/05 | 55 | 0 | 0.13 | 0.16 | 0.29 | 0.20 | +nan | 4,116 |
| 20261229/06 | 55 | 3 | 5.00 | -11.35 | -6.35 | -9.38 | +0.83 | 4,139 |
| 20261229/07 | 56 | 26 | 6.74 | -1.41 | 5.33 | 1.04 | -2.60 | 4,314 |
| 20261229/08 | 53 | 5 | 6.54 | 10.43 | 16.97 | 13.05 | -0.22 | 4,331 |
| 20261229/09 | 53 | 5 | 3.34 | -8.45 | -5.10 | -7.31 | -0.02 | 4,236 |
| 20261229/10 | 54 | 1 | 3.07 | -6.91 | -3.84 | -5.90 | +0.50 | 4,273 |
| 20261229/11 | 52 | 4 | 1.67 | -1.15 | 0.51 | -0.63 | -1.90 | 4,309 |
| 20261229/18 | 48 | 10 | 2.10 | -33.72 | -31.62 | -32.95 | +0.64 | 4,309 |
| 20261229/19 | 51 | 8 | 2.65 | -31.42 | -28.77 | -30.49 | -1.21 | 4,179 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -62.47 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.43 | -51.55 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 5.24 | -49.33 | -44.09 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.45 | -42.40 | -38.95 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -46.68 | -32.28 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 22.11 | 22.69 | 44.81 |
| Will Paul vs. Doumbe go the distance? | 4.13 | 41.45 | 45.59 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 27.62 | 48.91 | 76.53 |
| Will 4 Jensen Huang affairs be reported by December 31? | 29.84 | 49.61 | 79.45 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 38.18 | 59.54 | 97.73 |