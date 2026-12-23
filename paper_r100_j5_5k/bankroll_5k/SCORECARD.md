# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 100 (85.5 h of data).
- **Reward:** $734.16 (pessimistic $301.49, optimistic $1,118.58).
- **Fill PnL** (marked to mid): $-476.56 on 1,398 fills, $33,092 traded.
- **Net:** $257.60, pessimistic $-175.07. That is about $72 per day (pessimistic $-49).
- **Hours with a positive net:** 59 of 100.

- **Open inventory now:** $3,320.02 across 88 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $116.45, pessimistic $-316.22. Inventory at liquidation $3,178.87 against $3,320.02 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.15% (pessimistic -3.50%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 50 markets with about $5,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $220.72 (pessimistic $90.42, optimistic $330.21).
- **Fill PnL** (marked to mid): $-137.19 on 517 fills, $10,729 traded.
- **Net:** $83.53, pessimistic $-46.77. That is about $100 per day (pessimistic $-56).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/15 | 37 | 1 | 4.40 | -13.74 | -9.34 | -12.00 | +1.00 | 2,790 |
| 20261221/15 | 34 | 3 | 3.62 | -5.91 | -2.30 | -4.58 | +0.33 | 2,785 |
| 20261221/16 | 34 | 20 | 8.25 | -1.40 | 6.85 | 2.02 | -2.18 | 2,886 |
| 20261221/17 | 36 | 12 | 7.39 | -19.55 | -12.16 | -16.60 | -4.35 | 2,778 |
| 20261221/18 | 41 | 19 | 6.34 | 55.58 | 61.93 | 58.00 | -0.21 | 2,645 |
| 20261221/19 | 39 | 48 | 6.29 | 9.58 | 15.87 | 12.13 | +0.11 | 2,784 |
| 20261221/20 | 38 | 17 | 8.07 | 9.81 | 17.89 | 12.98 | +1.35 | 2,797 |
| 20261221/23 | 37 | 8 | 6.29 | -7.84 | -1.54 | -5.46 | -0.72 | 2,677 |
| 20261222/00 | 40 | 18 | 6.41 | -29.73 | -23.32 | -27.28 | -1.27 | 2,893 |
| 20261222/01 | 37 | 20 | 7.63 | -15.64 | -8.01 | -12.63 | -0.33 | 2,847 |
| 20261222/02 | 39 | 19 | 6.64 | -23.40 | -16.76 | -20.69 | -1.48 | 2,849 |
| 20261222/03 | 40 | 19 | 7.08 | 9.70 | 16.79 | 12.53 | -0.71 | 2,669 |
| 20261222/04 | 45 | 18 | 6.38 | -14.20 | -7.82 | -11.68 | -1.78 | 2,818 |
| 20261222/04 | 45 | 5 | 2.35 | 22.04 | 24.40 | 22.97 | +0.53 | 2,728 |
| 20261222/05 | 46 | 38 | 9.90 | 2.69 | 12.59 | 6.67 | -2.75 | 2,844 |
| 20261222/06 | 43 | 18 | 10.17 | 3.37 | 13.54 | 7.34 | -0.28 | 2,677 |
| 20261222/07 | 42 | 17 | 10.14 | -4.31 | 5.83 | -0.34 | -1.52 | 2,784 |
| 20261222/08 | 43 | 22 | 9.23 | -16.78 | -7.54 | -13.22 | +0.06 | 2,980 |
| 20261222/09 | 41 | 12 | 5.90 | 26.00 | 31.90 | 28.23 | -0.52 | 2,882 |
| 20261222/10 | 40 | 1 | 1.27 | -2.51 | -1.24 | -2.02 | -1.00 | 2,923 |
| 20261222/10 | 44 | 33 | 6.56 | 13.44 | 20.00 | 16.10 | -0.71 | 3,230 |
| 20261222/11 | 41 | 24 | 8.63 | 17.99 | 26.62 | 21.18 | -0.12 | 3,292 |
| 20261222/12 | 38 | 22 | 8.92 | -2.16 | 6.76 | 1.29 | -1.34 | 3,516 |
| 20261222/13 | 40 | 41 | 8.91 | -83.09 | -74.18 | -79.00 | -2.53 | 3,649 |
| 20261222/14 | 40 | 38 | 6.95 | 39.34 | 46.29 | 42.09 | +0.10 | 3,447 |
| 20261222/15 | 46 | 31 | 5.00 | -12.74 | -7.75 | -10.73 | -1.23 | 3,397 |
| 20261222/15 | 46 | 19 | 5.73 | -33.91 | -28.17 | -31.66 | -3.33 | 3,540 |
| 20261222/16 | 47 | 44 | 12.40 | 8.55 | 20.95 | 13.62 | -0.42 | 3,432 |
| 20261222/17 | 49 | 38 | 16.49 | 37.40 | 53.89 | 44.61 | -0.87 | 3,305 |
| 20261222/18 | 52 | 31 | 16.88 | -0.25 | 16.63 | 6.56 | -1.47 | 3,186 |
| 20261222/19 | 50 | 32 | 14.32 | -22.12 | -7.80 | -16.18 | -3.46 | 3,182 |
| 20261222/20 | 48 | 18 | 11.02 | 11.35 | 22.37 | 16.01 | +0.23 | 3,250 |
| 20261222/20 | 43 | 4 | 0.25 | -11.62 | -11.37 | -11.53 | -3.34 | 3,243 |
| 20261222/21 | 44 | 19 | 9.52 | -16.50 | -6.97 | -13.18 | -0.81 | 3,190 |
| 20261222/22 | 44 | 33 | 10.82 | 4.05 | 14.86 | 8.62 | -1.31 | 3,163 |
| 20261222/23 | 49 | 33 | 12.19 | -1.04 | 11.15 | 4.63 | -1.62 | 3,189 |
| 20261223/00 | 46 | 5 | 9.02 | -7.48 | 1.54 | -3.88 | +0.71 | 3,328 |
| 20261223/01 | 48 | 12 | 9.51 | -40.92 | -31.41 | -37.07 | -1.42 | 3,329 |
| 20261223/02 | 45 | 21 | 4.67 | 8.49 | 13.17 | 10.27 | -0.61 | 3,149 |
| 20261223/03 | 44 | 4 | 2.50 | -0.21 | 2.29 | 0.76 | -2.67 | 3,167 |
| 20261223/04 | 49 | 18 | 8.96 | 22.40 | 31.36 | 26.02 | -0.73 | 3,092 |
| 20261223/05 | 52 | 34 | 12.81 | -73.52 | -60.71 | -68.33 | -3.03 | 3,299 |
| 20261223/06 | 48 | 30 | 13.45 | -44.18 | -30.74 | -39.05 | -1.89 | 3,350 |
| 20261223/07 | 48 | 15 | 8.62 | -16.03 | -7.41 | -12.64 | -1.65 | 3,419 |
| 20261223/08 | 48 | 13 | 10.50 | 26.95 | 37.45 | 31.31 | -0.98 | 3,312 |
| 20261223/09 | 44 | 4 | 1.75 | -5.46 | -3.71 | -4.72 | -1.05 | 3,258 |
| 20261223/09 | 47 | 10 | 7.07 | -3.48 | 3.59 | -0.58 | -0.24 | 3,394 |
| 20261223/10 | 50 | 11 | 10.30 | -6.27 | 4.03 | -1.74 | -1.94 | 3,320 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 10.79 | -42.70 | -31.91 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 7.29 | -38.49 | -31.19 |
| Will the average Ornn H100 rental price in January 2027 be above $2.90? | 6.02 | -36.46 | -30.44 |
| Anthropic announces its own chip before 2028? | 7.17 | -31.00 | -23.83 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -33.21 | -18.81 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 3.00 | -21.33 | -18.33 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.97 | -19.00 | -17.03 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.95 | 14.26 | 19.21 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.26 | 14.96 | 24.22 |
| Will Anthropic have the best AI model at the end of December 2026? | 5.61 | 22.51 | 28.12 |
| Will OpenAI have the best AI model at the end of December 2026? | 6.63 | 33.53 | 40.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.70 | 29.42 | 46.12 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Will Variational launch a token by December 31, 2026? | 7.38 | 43.23 | 50.61 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |