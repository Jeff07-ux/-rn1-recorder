# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 306 (263.9 h of data).
- **Reward:** $1,866.80 (pessimistic $748.04, optimistic $2,746.60).
- **Fill PnL** (marked to mid): $-717.01 on 4,369 fills, $100,264 traded.
- **Net:** $1,149.79, pessimistic $31.03. That is about $105 per day (pessimistic $3).
- **Hours with a positive net:** 190 of 306.

- **Open inventory now:** $4,518.75 across 182 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $955.78, pessimistic $-162.98. Inventory at liquidation $4,324.74 against $4,518.75 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +23.00% (pessimistic +0.62%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 52 markets with about $6,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $131.50 (pessimistic $50.33, optimistic $183.40).
- **Fill PnL** (marked to mid): $-65.02 on 317 fills, $8,318 traded.
- **Net:** $66.48, pessimistic $-14.70. That is about $75 per day (pessimistic $-17).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/15 | 53 | 5 | 2.62 | 4.90 | 7.53 | 5.74 | +0.45 | 4,461 |
| 20261231/16 | 52 | 1 | 1.57 | -9.85 | -8.27 | -9.26 | +0.50 | 4,428 |
| 20261231/16 | 52 | 3 | 1.57 | 1.71 | 3.27 | 2.26 | +0.20 | 4,448 |
| 20261231/17 | 54 | 17 | 4.65 | -13.76 | -9.12 | -12.00 | -0.12 | 4,558 |
| 20261231/18 | 53 | 22 | 4.55 | 5.84 | 10.39 | 7.73 | -0.01 | 4,597 |
| 20261231/19 | 51 | 9 | 3.94 | 7.28 | 11.23 | 8.64 | -0.06 | 4,514 |
| 20261231/20 | 52 | 30 | 10.79 | 5.63 | 16.43 | 9.64 | +0.96 | 4,519 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -62.47 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.43 | -51.55 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 4.01 | -53.06 | -49.05 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 5.24 | -47.93 | -42.69 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.45 | -42.40 | -38.95 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 23.06 | 27.67 | 50.72 |
| Will the Ornn H100 Index be between $2.50 and $3.00 on December 31, 2026? | 8.55 | 42.81 | 51.36 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Israel x Iran ceasefire continues through January 31, 2027? | 9.08 | 55.86 | 64.94 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 27.62 | 48.91 | 76.53 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |
| Will 4 Jensen Huang affairs be reported by December 31? | 33.85 | 51.64 | 85.49 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 38.18 | 59.54 | 97.73 |