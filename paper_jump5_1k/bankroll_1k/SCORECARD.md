# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $12.84 (pessimistic $6.02, optimistic $16.40).
- **Fill PnL** (marked to mid): $-6.95 on 7 fills, $242 traded.
- **Net:** $5.89, pessimistic $-0.93. That is about $71 per day (pessimistic $-11).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $224.83 across 4 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.59% (pessimistic -0.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $12.84 (pessimistic $6.02, optimistic $16.40).
- **Fill PnL** (marked to mid): $-6.95 on 7 fills, $242 traded.
- **Net:** $5.89, pessimistic $-0.93. That is about $71 per day (pessimistic $-11).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |
| 20261219/15 | 9 | 4 | 8.05 | 3.55 | 11.60 | 7.64 | +1.52 | 225 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.47 | -8.45 | -6.98 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.83 | -1.50 | -0.67 |
| Will the Ornn H200 Index be between $5.00 and $5.50 on December 31, 2026? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the Bank of Israel decrease the Bank of Israel Interest Rate by 25 bps at t | 0.10 | 0.00 | 0.10 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.28 | 0.00 | 0.28 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Winston Peters be the next New Zealand Minister of Foreign Affairs? | 0.40 | 0.00 | 0.40 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Tesla deliver between 500000 and 525000 vehicles in Q4 2026 | 0.66 | 0.00 | 0.66 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.99 | 0.00 | 0.99 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will Spider-Man die in Avengers: Doomsday? | 2.72 | 0.09 | 2.81 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.91 | 2.90 | 3.81 |