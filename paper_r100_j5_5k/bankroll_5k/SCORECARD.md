# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 117 (100.1 h of data).
- **Reward:** $854.82 (pessimistic $349.34, optimistic $1,300.76).
- **Fill PnL** (marked to mid): $-580.72 on 1,600 fills, $38,094 traded.
- **Net:** $274.10, pessimistic $-231.38. That is about $66 per day (pessimistic $-55).
- **Hours with a positive net:** 67 of 117.

- **Open inventory now:** $3,328.18 across 96 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $130.25, pessimistic $-375.23. Inventory at liquidation $3,184.33 against $3,328.18 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.48% (pessimistic -4.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 53 markets with about $6,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $185.15 (pessimistic $74.09, optimistic $278.60).
- **Fill PnL** (marked to mid): $-226.15 on 319 fills, $7,429 traded.
- **Net:** $-41.00, pessimistic $-152.06. That is about $-48 per day (pessimistic $-177).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261223/11 | 49 | 6 | 9.14 | -4.02 | 5.12 | 0.03 | +0.85 | 3,327 |
| 20261223/12 | 49 | 8 | 9.24 | 11.87 | 21.11 | 15.73 | -0.48 | 3,431 |
| 20261223/13 | 55 | 8 | 7.64 | -15.26 | -7.62 | -12.23 | -11.24 | 3,356 |
| 20261223/14 | 55 | 4 | 5.00 | -41.99 | -36.98 | -39.90 | +0.55 | 3,437 |
| 20261223/14 | 53 | 16 | 3.66 | -18.45 | -14.79 | -16.87 | -0.27 | 3,317 |
| 20261223/15 | 55 | 26 | 9.42 | -58.96 | -49.54 | -55.10 | -2.58 | 3,252 |
| 20261223/16 | 56 | 14 | 8.35 | -6.63 | 1.73 | -3.34 | -3.93 | 3,226 |
| 20261223/17 | 57 | 12 | 8.58 | 100.31 | 108.89 | 103.68 | -2.39 | 3,330 |
| 20261223/18 | 54 | 15 | 8.13 | -18.58 | -10.46 | -15.38 | -2.28 | 3,380 |
| 20261223/19 | 58 | 13 | 7.59 | -1.97 | 5.62 | 0.92 | +0.57 | 3,377 |
| 20261223/19 | 54 | 0 | 0.20 | 0.71 | 0.91 | 0.78 | +nan | 3,378 |
| 20261223/20 | 56 | 6 | 6.62 | -9.57 | -2.95 | -7.11 | +0.23 | 3,296 |
| 20261223/21 | 59 | 10 | 11.46 | -10.45 | 1.02 | -6.08 | -1.65 | 3,355 |
| 20261223/22 | 57 | 16 | 8.35 | 4.72 | 13.07 | 7.95 | -1.24 | 3,479 |
| 20261223/23 | 58 | 10 | 7.30 | -10.13 | -2.83 | -7.43 | +0.30 | 3,485 |
| 20261224/00 | 57 | 34 | 7.20 | -9.97 | -2.78 | -7.28 | +1.12 | 3,373 |
| 20261224/01 | 53 | 4 | 2.75 | -15.78 | -13.04 | -14.69 | +0.29 | 3,328 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 2.73 | -38.87 | -36.14 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 10.79 | -42.70 | -31.91 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 7.29 | -38.49 | -31.20 |
| Will the average Ornn H100 rental price in January 2027 be above $2.90? | 6.02 | -36.46 | -30.44 |
| Anthropic announces its own chip before 2028? | 7.66 | -35.00 | -27.34 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -35.93 | -21.53 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.93 | 15.76 | 25.68 |
| Will OpenAI have the best AI model at the end of December 2026? | 8.25 | 18.43 | 26.68 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 13.36 | 14.94 | 28.30 |
| Will Variational launch a token by December 31, 2026? | 9.31 | 26.46 | 35.76 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.18 | 33.87 | 52.04 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |