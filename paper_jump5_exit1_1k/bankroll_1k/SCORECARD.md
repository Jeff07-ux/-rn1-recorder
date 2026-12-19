# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $29.75 (pessimistic $14.38, optimistic $36.51).
- **Fill PnL** (marked to mid): $-2.17 on 47 fills, $724 traded.
- **Net:** $27.58, pessimistic $12.20. That is about $163 per day (pessimistic $72).
- **Hours with a positive net:** 4 of 5.

- **Open inventory now:** $345.35 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-0.17, pessimistic $-15.55. Inventory at liquidation $317.60 against $345.35 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.76% (pessimistic +1.22%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $29.75 (pessimistic $14.38, optimistic $36.51).
- **Fill PnL** (marked to mid): $-2.17 on 47 fills, $724 traded.
- **Net:** $27.58, pessimistic $12.20. That is about $163 per day (pessimistic $72).
- **Hours with a positive net:** 4 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 10 | 3 | 8.83 | 0.33 | 9.15 | 5.09 | +1.39 | 7 |
| 20261219/16 | 9 | 0 | 0.73 | -0.15 | 0.58 | 0.18 | +nan | 7 |
| 20261219/16 | 10 | 11 | 5.20 | -8.23 | -3.03 | -5.72 | -2.13 | 103 |
| 20261219/17 | 9 | 21 | 8.84 | -1.36 | 7.48 | 2.72 | -4.22 | 245 |
| 20261219/18 | 8 | 12 | 6.15 | 7.24 | 13.39 | 9.92 | +0.08 | 345 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.07 | -3.23 | -2.16 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the Bank of Israel decrease the Bank of Israel Interest Rate by 25 bps at t | 0.10 | 0.00 | 0.10 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Will the median home value in the US be less than $403,000 on December 31? | 3.38 | -1.42 | 1.95 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.98 | -0.60 | 2.38 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.17 | 0.00 | 3.17 |
| Teyonah Parris as Monica Rambeau? | 1.63 | 3.78 | 5.41 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 1.09 | 4.42 | 5.51 |
| Will Spider-Man die in Avengers: Doomsday? | 7.44 | 0.07 | 7.51 |