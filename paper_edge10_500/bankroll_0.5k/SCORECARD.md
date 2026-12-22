# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $3.57 (pessimistic $1.37, optimistic $6.04).
- **Fill PnL** (marked to mid): $-5.45 on 3 fills, $95 traded.
- **Net:** $-1.88, pessimistic $-4.08. That is about $-11 per day (pessimistic $-24).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $89.55 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-2.11, pessimistic $-4.31. Inventory at liquidation $89.32 against $89.55 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.38% (pessimistic -0.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $3.57 (pessimistic $1.37, optimistic $6.04).
- **Fill PnL** (marked to mid): $-5.45 on 3 fills, $95 traded.
- **Net:** $-1.88, pessimistic $-4.08. That is about $-11 per day (pessimistic $-24).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 5 | 0 | 0.93 | 0.00 | 0.93 | 0.46 | +nan | 0 |
| 20261222/04 | 5 | 3 | 0.80 | -4.35 | -3.55 | -4.04 | -4.85 | 91 |
| 20261222/05 | 5 | 0 | 0.80 | -0.20 | 0.60 | -0.01 | +nan | 90 |
| 20261222/06 | 4 | 0 | 1.04 | -0.90 | 0.14 | -0.48 | +nan | 90 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.56 | -5.45 | -4.89 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will the median home value in Austin Metro be less than $397,000 on December 31? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.07 | 0.00 | 0.07 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.09 | 0.00 | 0.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.20 | 0.00 | 0.20 |
| Will Trump resign by end of 2027? | 0.21 | 0.00 | 0.21 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.09 | 0.00 | 0.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.20 | 0.00 | 0.20 |
| Will Trump resign by end of 2027? | 0.21 | 0.00 | 0.21 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 0.24 | 0.00 | 0.24 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.33 | 0.00 | 0.33 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 0.42 | 0.00 | 0.42 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.85 | 0.00 | 0.85 |