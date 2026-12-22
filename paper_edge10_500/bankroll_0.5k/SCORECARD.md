# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 18 (18.1 h of data).
- **Reward:** $21.36 (pessimistic $7.14, optimistic $28.07).
- **Fill PnL** (marked to mid): $-14.94 on 39 fills, $743 traded.
- **Net:** $6.41, pessimistic $-7.81. That is about $9 per day (pessimistic $-10).
- **Hours with a positive net:** 12 of 18.

- **Open inventory now:** $184.69 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1.73, pessimistic $-12.49. Inventory at liquidation $180.01 against $184.69 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.28% (pessimistic -1.56%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 18 (18.1 h of data).
- **Reward:** $21.36 (pessimistic $7.14, optimistic $28.07).
- **Fill PnL** (marked to mid): $-14.94 on 39 fills, $743 traded.
- **Net:** $6.41, pessimistic $-7.81. That is about $9 per day (pessimistic $-10).
- **Hours with a positive net:** 12 of 18.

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
| 20261222/14 | 4 | 4 | 0.85 | 0.37 | 1.22 | 0.67 | +0.45 | 100 |
| 20261222/15 | 5 | 0 | 0.57 | 0.95 | 1.52 | 1.17 | +nan | 101 |
| 20261222/16 | 6 | 8 | 1.14 | -9.66 | -8.52 | -9.16 | -0.44 | 262 |
| 20261222/17 | 7 | 1 | 0.57 | -2.45 | -1.88 | -2.22 | -1.00 | 173 |
| 20261222/18 | 5 | 12 | 2.68 | 6.35 | 9.03 | 7.10 | -0.60 | 168 |
| 20261222/19 | 4 | 4 | 1.24 | -0.33 | 0.90 | 0.10 | +0.46 | 174 |
| 20261222/20 | 4 | 2 | 1.92 | 0.75 | 2.67 | 1.45 | +0.45 | 185 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.99 | -6.70 | -5.71 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 2.38 | -6.13 | -3.75 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.49 | -3.00 | -2.51 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 1.65 | -1.74 | -0.09 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.03 | 0.00 | 0.03 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.05 | 0.00 | 0.05 |
| Will the median home value in Austin Metro be less than $397,000 on December 31? | 0.05 | 0.00 | 0.05 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.47 | 0.00 | 0.47 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.73 | 0.00 | 0.73 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.85 | 0.00 | 0.85 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.85 | 0.00 | 0.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 1.49 | 0.00 | 1.49 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 1.50 | 0.00 | 1.50 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.57 | 0.00 | 1.57 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 5.93 | 2.63 | 8.56 |