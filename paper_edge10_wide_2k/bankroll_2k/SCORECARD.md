# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 9 (9.1 h of data).
- **Reward:** $26.08 (pessimistic $8.35, optimistic $32.72).
- **Fill PnL** (marked to mid): $-19.07 on 23 fills, $494 traded.
- **Net:** $7.02, pessimistic $-10.71. That is about $19 per day (pessimistic $-28).
- **Hours with a positive net:** 6 of 9.

- **Open inventory now:** $373.80 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-2.48, pessimistic $-20.21. Inventory at liquidation $364.30 against $373.80 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +0.35% (pessimistic -0.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (9.1 h of data).
- **Reward:** $26.08 (pessimistic $8.35, optimistic $32.72).
- **Fill PnL** (marked to mid): $-19.07 on 23 fills, $494 traded.
- **Net:** $7.02, pessimistic $-10.71. That is about $19 per day (pessimistic $-28).
- **Hours with a positive net:** 6 of 9.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 18 | 2 | 2.00 | -2.06 | -0.07 | -1.21 | -4.60 | 90 |
| 20261222/04 | 20 | 5 | 2.05 | -2.87 | -0.83 | -2.16 | -1.45 | 181 |
| 20261222/05 | 19 | 1 | 2.33 | 0.20 | 2.54 | 0.93 | +1.50 | 182 |
| 20261222/06 | 17 | 0 | 5.35 | -1.05 | 4.30 | 0.27 | +nan | 181 |
| 20261222/07 | 21 | 2 | 3.90 | 0.43 | 4.33 | 1.82 | -0.35 | 274 |
| 20261222/08 | 18 | 1 | 4.04 | -0.28 | 3.75 | 1.05 | +0.50 | 274 |
| 20261222/09 | 19 | 2 | 2.03 | -1.65 | 0.38 | -0.93 | +0.50 | 280 |
| 20261222/10 | 18 | 9 | 2.28 | -11.22 | -8.94 | -10.50 | -0.36 | 345 |
| 20261222/11 | 17 | 1 | 2.11 | -0.56 | 1.54 | 0.01 | -0.40 | 374 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.77 | -7.25 | -6.48 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 1.16 | -7.45 | -6.29 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.40 | -4.50 | -4.10 |
| Will Catherine Pollard be the interim UN Secretary-General? | 0.91 | -4.57 | -3.66 |
| Will the next GPT Sol model (6.3+) be released on December 23, 2026? | 0.00 | 0.00 | 0.00 |
| Will it rain in Atlanta, GA on December 22? | 0.00 | 0.00 | 0.00 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.89 | 0.00 | 0.89 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.92 | 0.00 | 0.92 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.06 | 0.00 | 1.06 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.22 | 0.00 | 1.22 |
| Will Anthropic be the best AI lab on the Vals RSI Index at the end of December 2 | 1.38 | 0.00 | 1.38 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 1.50 | 0.00 | 1.50 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.57 | 0.00 | 1.57 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 2.32 | 4.82 | 7.14 |