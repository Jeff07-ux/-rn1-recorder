# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 15 (15.1 h of data).
- **Reward:** $40.32 (pessimistic $13.08, optimistic $50.36).
- **Fill PnL** (marked to mid): $-35.07 on 46 fills, $1,295 traded.
- **Net:** $5.24, pessimistic $-22.00. That is about $8 per day (pessimistic $-35).
- **Hours with a positive net:** 9 of 15.

- **Open inventory now:** $448.65 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.36, pessimistic $-30.60. Inventory at liquidation $440.05 against $448.65 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +0.26% (pessimistic -1.10%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 15 (15.1 h of data).
- **Reward:** $40.32 (pessimistic $13.08, optimistic $50.36).
- **Fill PnL** (marked to mid): $-35.07 on 46 fills, $1,295 traded.
- **Net:** $5.24, pessimistic $-22.00. That is about $8 per day (pessimistic $-35).
- **Hours with a positive net:** 9 of 15.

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
| 20261222/12 | 17 | 0 | 2.63 | -0.16 | 2.47 | 0.46 | +nan | 372 |
| 20261222/13 | 17 | 5 | 1.83 | -5.13 | -3.30 | -4.61 | +0.00 | 640 |
| 20261222/14 | 13 | 4 | 0.82 | 0.81 | 1.63 | 1.13 | +0.45 | 456 |
| 20261222/15 | 14 | 5 | 1.34 | 1.30 | 2.63 | 1.86 | +0.53 | 358 |
| 20261222/16 | 19 | 8 | 3.94 | -7.27 | -3.33 | -5.87 | -0.48 | 632 |
| 20261222/17 | 19 | 1 | 3.67 | -5.56 | -1.88 | -4.26 | -0.00 | 449 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Paul vs. Doumbe end in a draw or No Contest? | 0.63 | -11.50 | -10.87 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.94 | -7.55 | -6.61 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.82 | -5.00 | -4.18 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.50 | -4.50 | -4.00 |
| Will Catherine Pollard be the interim UN Secretary-General? | 0.91 | -4.57 | -3.66 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 2.08 | -2.95 | -0.87 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -1.00 | -0.64 |
| Will Mexico’s November unemployment rate be between 3.1% and 3.2%? | 0.22 | -0.30 | -0.08 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.25 | 0.00 | 1.25 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 1.50 | 0.00 | 1.50 |
| Will Anthropic be the best AI lab on the Vals RSI Index at the end of December 2 | 1.56 | 0.00 | 1.56 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.57 | 0.00 | 1.57 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 1.77 | 0.00 | 1.77 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.90 | 0.00 | 1.90 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 5.78 | 0.13 | 5.92 |
| Will Miloš Pavlović (former dean of FDU) be the next Prime Minister of Serbia? | 0.65 | 5.39 | 6.04 |