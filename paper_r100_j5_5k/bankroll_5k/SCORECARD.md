# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 299 (257.9 h of data).
- **Reward:** $1,837.10 (pessimistic $737.05, optimistic $2,705.82).
- **Fill PnL** (marked to mid): $-718.77 on 4,282 fills, $98,252 traded.
- **Net:** $1,118.34, pessimistic $18.28. That is about $104 per day (pessimistic $2).
- **Hours with a positive net:** 185 of 299.

- **Open inventory now:** $4,264.40 across 179 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $929.10, pessimistic $-170.96. Inventory at liquidation $4,075.16 against $4,264.40 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +22.37% (pessimistic +0.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 52 markets with about $5,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $132.98 (pessimistic $52.67, optimistic $190.97).
- **Fill PnL** (marked to mid): $-11.39 on 298 fills, $8,296 traded.
- **Net:** $121.59, pessimistic $41.28. That is about $137 per day (pessimistic $47).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/18 | 48 | 10 | 2.10 | -33.72 | -31.62 | -32.95 | +0.64 | 4,309 |
| 20261229/19 | 51 | 8 | 2.65 | -31.42 | -28.77 | -30.49 | -1.21 | 4,179 |
| 20261229/20 | 53 | 5 | 3.73 | 6.15 | 9.88 | 7.52 | -0.62 | 4,144 |
| 20261229/21 | 54 | 2 | 2.35 | -1.95 | 0.40 | -0.99 | -0.50 | 4,142 |
| 20261229/22 | 57 | 4 | 3.96 | 9.10 | 13.06 | 10.93 | +0.69 | 4,177 |
| 20261229/23 | 57 | 10 | 1.63 | 0.39 | 2.02 | 1.02 | -0.39 | 4,142 |
| 20261229/23 | 55 | 1 | 0.82 | -0.98 | -0.17 | -0.67 | +0.50 | 4,070 |
| 20261230/00 | 56 | 3 | 2.57 | -5.49 | -2.92 | -4.49 | -2.98 | 4,090 |
| 20261230/01 | 59 | 11 | 2.53 | -25.26 | -22.73 | -24.33 | -0.71 | 4,150 |
| 20261230/02 | 62 | 4 | 2.71 | 34.93 | 37.64 | 35.88 | -1.20 | 4,061 |
| 20261230/03 | 67 | 8 | 5.52 | 12.83 | 18.35 | 14.95 | -1.59 | 4,000 |
| 20261230/04 | 66 | 10 | 4.77 | -3.39 | 1.37 | -1.57 | -1.06 | 4,001 |
| 20261230/04 | 64 | 0 | 0.15 | -0.23 | -0.08 | -0.17 | +nan | 4,001 |
| 20261230/05 | 68 | 5 | 3.66 | 12.91 | 16.57 | 14.33 | -1.03 | 4,024 |
| 20261230/06 | 63 | 1 | 4.44 | -8.45 | -4.01 | -6.76 | +1.50 | 4,007 |
| 20261230/07 | 63 | 8 | 4.04 | 11.86 | 15.90 | 13.59 | +1.56 | 3,866 |
| 20261230/08 | 62 | 10 | 3.71 | 4.69 | 8.40 | 6.08 | -0.96 | 3,927 |
| 20261230/09 | 59 | 4 | 1.80 | 2.28 | 4.08 | 2.90 | -0.36 | 3,864 |
| 20261230/10 | 60 | 2 | 0.64 | -2.17 | -1.53 | -1.97 | -0.42 | 3,868 |
| 20261230/10 | 61 | 1 | 0.98 | 3.93 | 4.91 | 4.24 | +0.50 | 3,877 |
| 20261230/11 | 63 | 4 | 2.63 | 10.00 | 12.63 | 10.98 | -1.25 | 3,828 |
| 20261230/12 | 63 | 14 | 3.61 | -8.30 | -4.68 | -7.07 | -0.71 | 3,927 |
| 20261230/13 | 63 | 8 | 2.55 | -0.93 | 1.62 | -0.01 | -0.92 | 3,955 |
| 20261230/14 | 64 | 14 | 2.63 | 32.96 | 35.58 | 33.92 | +0.11 | 3,960 |
| 20261230/15 | 55 | 14 | 2.88 | 33.07 | 35.95 | 34.22 | -0.08 | 4,043 |
| 20261230/15 | 54 | 2 | 1.13 | 12.42 | 13.54 | 12.85 | -0.53 | 4,020 |
| 20261230/16 | 53 | 17 | 7.89 | 14.60 | 22.49 | 18.19 | -1.42 | 3,983 |
| 20261230/17 | 53 | 4 | 4.66 | -6.11 | -1.45 | -4.12 | -0.31 | 3,947 |
| 20261230/18 | 52 | 4 | 6.04 | -3.72 | 2.32 | -1.13 | +0.15 | 3,931 |
| 20261230/19 | 52 | 11 | 4.61 | 10.20 | 14.81 | 12.17 | -0.56 | 4,135 |
| 20261230/20 | 52 | 16 | 3.97 | -5.06 | -1.09 | -3.43 | -1.65 | 4,305 |
| 20261230/21 | 50 | 2 | 1.16 | 9.25 | 10.41 | 9.75 | -0.50 | 4,195 |
| 20261231/00 | 53 | 7 | 1.78 | -2.61 | -0.83 | -2.00 | +1.77 | 4,094 |
| 20261231/01 | 52 | 3 | 3.44 | -4.42 | -0.98 | -3.18 | +0.50 | 4,178 |
| 20261231/02 | 55 | 9 | 3.80 | -19.57 | -15.77 | -18.14 | -0.27 | 4,110 |
| 20261231/03 | 51 | 16 | 4.22 | -9.95 | -5.73 | -8.24 | -0.90 | 4,223 |
| 20261231/04 | 54 | 24 | 11.41 | -4.40 | 7.01 | 0.37 | -0.03 | 4,460 |
| 20261231/05 | 52 | 38 | 10.00 | -52.41 | -42.41 | -47.71 | -0.40 | 4,572 |
| 20261231/05 | 54 | 5 | 5.56 | 42.09 | 47.65 | 44.42 | +0.71 | 4,594 |
| 20261231/06 | 52 | 20 | 7.98 | 3.87 | 11.84 | 6.74 | -0.86 | 4,511 |
| 20261231/07 | 48 | 12 | 12.45 | 19.08 | 31.53 | 23.92 | +0.05 | 4,337 |
| 20261231/08 | 48 | 15 | 5.30 | -9.37 | -4.08 | -7.48 | -0.20 | 4,350 |
| 20261231/09 | 51 | 21 | 10.04 | 6.23 | 16.27 | 9.82 | -0.33 | 4,485 |
| 20261231/10 | 50 | 16 | 4.59 | -22.33 | -17.75 | -20.83 | -0.31 | 4,389 |
| 20261231/11 | 54 | 9 | 5.63 | 0.12 | 5.75 | 2.23 | -2.05 | 4,284 |
| 20261231/12 | 55 | 9 | 3.99 | -10.81 | -6.82 | -9.43 | -0.38 | 4,234 |
| 20261231/13 | 54 | 16 | 7.07 | -10.41 | -3.34 | -7.74 | -1.87 | 4,223 |
| 20261231/14 | 52 | 8 | 3.37 | -1.12 | 2.25 | 0.05 | -0.61 | 4,264 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -62.47 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.43 | -51.55 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 5.24 | -47.93 | -42.69 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.45 | -42.40 | -38.95 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -46.68 | -32.28 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 22.93 | 25.17 | 48.10 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Israel x Iran ceasefire continues through January 31, 2027? | 6.17 | 51.77 | 57.94 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 27.62 | 48.91 | 76.53 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |
| Will 4 Jensen Huang affairs be reported by December 31? | 33.58 | 56.73 | 90.31 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 38.18 | 59.54 | 97.73 |