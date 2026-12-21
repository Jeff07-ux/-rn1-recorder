# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $7.00 (pessimistic $3.23, optimistic $10.18).
- **Fill PnL** (marked to mid): $-19.43 on 33 fills, $787 traded.
- **Net:** $-12.43, pessimistic $-16.20. That is about $-149 per day (pessimistic $-194).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $167.12 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-17.56, pessimistic $-21.33. Inventory at liquidation $161.99 against $167.12 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.49% (pessimistic -3.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $7.00 (pessimistic $3.23, optimistic $10.18).
- **Fill PnL** (marked to mid): $-19.43 on 33 fills, $787 traded.
- **Net:** $-12.43, pessimistic $-16.20. That is about $-149 per day (pessimistic $-194).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.52 | 8.41 | 12.93 | 10.48 | -0.34 | 102 |
| 20261221/01 | 3 | 21 | 2.49 | -27.84 | -25.35 | -26.68 | +0.44 | 167 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Spider-Man die in Avengers: Doomsday? | 1.91 | -8.19 | -6.28 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Spider-Man die in Avengers: Doomsday? | 1.91 | -8.19 | -6.28 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |