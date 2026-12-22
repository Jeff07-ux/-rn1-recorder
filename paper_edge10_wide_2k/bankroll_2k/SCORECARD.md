# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 7 (7.0 h of data).
- **Reward:** $21.70 (pessimistic $7.06, optimistic $27.57).
- **Fill PnL** (marked to mid): $-7.28 on 13 fills, $387 traded.
- **Net:** $14.41, pessimistic $-0.23. That is about $49 per day (pessimistic $-1).
- **Hours with a positive net:** 5 of 7.

- **Open inventory now:** $279.58 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $10.68, pessimistic $-3.96. Inventory at liquidation $275.85 against $279.58 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +0.72% (pessimistic -0.01%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (7.0 h of data).
- **Reward:** $21.70 (pessimistic $7.06, optimistic $27.57).
- **Fill PnL** (marked to mid): $-7.28 on 13 fills, $387 traded.
- **Net:** $14.41, pessimistic $-0.23. That is about $49 per day (pessimistic $-1).
- **Hours with a positive net:** 5 of 7.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.71 | -6.15 | -5.44 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.36 | -3.50 | -3.14 |
| Will the next GPT Sol model (6.3+) be released on December 23, 2026? | 0.00 | 0.00 | 0.00 |
| Will it rain in Atlanta, GA on December 22? | 0.00 | 0.00 | 0.00 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.02 | 0.00 | 0.02 |
| Will Paola & Chiara win the Sanremo 2027 Cover Night? | 0.02 | 0.00 | 0.02 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.03 | 0.00 | 0.03 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.92 | 0.00 | 0.92 |
| Will Anthropic be the best AI lab on the Vals RSI Index at the end of December 2 | 1.04 | 0.00 | 1.04 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.06 | 0.00 | 1.06 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.22 | 0.00 | 1.22 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 1.50 | 0.00 | 1.50 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.57 | 0.00 | 1.57 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 0.59 | 1.50 | 2.09 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 1.36 | 0.85 | 2.21 |