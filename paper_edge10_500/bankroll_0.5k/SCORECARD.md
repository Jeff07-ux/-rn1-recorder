# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 11 (11.1 h of data).
- **Reward:** $12.40 (pessimistic $4.00, optimistic $16.25).
- **Fill PnL** (marked to mid): $-10.92 on 8 fills, $195 traded.
- **Net:** $1.48, pessimistic $-6.92. That is about $3 per day (pessimistic $-15).
- **Hours with a positive net:** 7 of 11.

- **Open inventory now:** $183.94 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-1.74, pessimistic $-10.14. Inventory at liquidation $180.72 against $183.94 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.30% (pessimistic -1.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 11 (11.1 h of data).
- **Reward:** $12.40 (pessimistic $4.00, optimistic $16.25).
- **Fill PnL** (marked to mid): $-10.92 on 8 fills, $195 traded.
- **Net:** $1.48, pessimistic $-6.92. That is about $3 per day (pessimistic $-15).
- **Hours with a positive net:** 7 of 11.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 5 | 0 | 0.93 | 0.00 | 0.93 | 0.46 | +nan | 0 |
| 20261222/04 | 5 | 3 | 0.80 | -4.35 | -3.55 | -4.04 | -4.85 | 91 |
| 20261222/05 | 5 | 0 | 0.80 | -0.20 | 0.60 | -0.01 | +nan | 90 |
| 20261222/06 | 4 | 0 | 1.04 | -0.90 | 0.14 | -0.48 | +nan | 90 |
| 20261222/07 | 5 | 0 | 2.49 | 1.10 | 3.59 | 1.99 | +nan | 91 |
| 20261222/08 | 5 | 0 | 1.71 | -1.05 | 0.66 | -0.61 | +nan | 90 |
| 20261222/09 | 5 | 0 | 0.68 | -0.75 | -0.07 | -0.48 | +nan | 89 |
| 20261222/10 | 5 | 4 | 0.79 | -2.24 | -1.44 | -1.94 | -0.89 | 158 |
| 20261222/11 | 5 | 1 | 1.12 | -0.49 | 0.63 | -0.22 | -0.40 | 186 |
| 20261222/12 | 4 | 0 | 1.48 | 0.49 | 1.97 | 0.78 | +nan | 186 |
| 20261222/13 | 6 | 0 | 0.55 | -2.53 | -1.97 | -2.35 | +nan | 184 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.85 | -6.90 | -6.05 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 0.83 | -2.86 | -2.03 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.03 | 0.00 | 0.03 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.05 | 0.00 | 0.05 |
| Will the median home value in Austin Metro be less than $397,000 on December 31? | 0.05 | 0.00 | 0.05 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 1.21 | -1.16 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.40 | 0.00 | 0.40 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.47 | 0.00 | 0.47 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.73 | 0.00 | 0.73 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.85 | 0.00 | 0.85 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.85 | 0.00 | 0.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 1.49 | 0.00 | 1.49 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 1.50 | 0.00 | 1.50 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.57 | 0.00 | 1.57 |