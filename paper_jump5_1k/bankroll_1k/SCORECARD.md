# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $34.24 (pessimistic $15.68, optimistic $43.44).
- **Fill PnL** (marked to mid): $-26.45 on 47 fills, $974 traded.
- **Net:** $7.79, pessimistic $-10.77. That is about $31 per day (pessimistic $-43).
- **Hours with a positive net:** 4 of 7.

- **Open inventory now:** $664.83 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-32.01, pessimistic $-50.57. Inventory at liquidation $625.03 against $664.83 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.78% (pessimistic -1.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $34.24 (pessimistic $15.68, optimistic $43.44).
- **Fill PnL** (marked to mid): $-26.45 on 47 fills, $974 traded.
- **Net:** $7.79, pessimistic $-10.77. That is about $31 per day (pessimistic $-43).
- **Hours with a positive net:** 4 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |
| 20261219/15 | 9 | 4 | 8.05 | 3.55 | 11.60 | 7.64 | +1.52 | 225 |
| 20261219/16 | 8 | 0 | 0.61 | 6.27 | 6.87 | 6.55 | +nan | 231 |
| 20261219/16 | 9 | 12 | 4.53 | -6.65 | -2.11 | -4.52 | -2.75 | 263 |
| 20261219/17 | 9 | 16 | 8.79 | -3.64 | 5.15 | 0.37 | -5.46 | 471 |
| 20261219/18 | 6 | 8 | 4.61 | 6.77 | 11.38 | 8.83 | +0.54 | 655 |
| 20261219/19 | 7 | 4 | 2.86 | -22.25 | -19.39 | -21.07 | -1.23 | 665 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 2.26 | -9.36 | -7.10 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.22 | -6.69 | -4.47 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.33 | -5.50 | -4.17 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Ornn H200 Index be between $5.00 and $5.50 on December 31, 2026? | 0.05 | 0.00 | 0.05 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.07 | 0.00 | 0.07 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 0.92 | 0.68 | 1.60 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.66 | -0.60 | 2.06 |
| Will the median home value in the US be less than $403,000 on December 31? | 3.28 | -0.90 | 2.38 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.17 | 0.00 | 3.17 |
| Will Spider-Man die in Avengers: Doomsday? | 6.87 | -0.52 | 6.35 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |