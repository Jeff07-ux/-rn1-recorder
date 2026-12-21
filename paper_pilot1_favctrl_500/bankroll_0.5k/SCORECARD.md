# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $8.68 (pessimistic $3.86, optimistic $12.75).
- **Fill PnL** (marked to mid): $-13.19 on 42 fills, $1,035 traded.
- **Net:** $-4.51, pessimistic $-9.33. That is about $-27 per day (pessimistic $-56).
- **Hours with a positive net:** 2 of 4.

- **Open inventory now:** $321.98 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-11.50, pessimistic $-16.32. Inventory at liquidation $314.99 against $321.98 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.90% (pessimistic -1.87%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $8.68 (pessimistic $3.86, optimistic $12.75).
- **Fill PnL** (marked to mid): $-13.19 on 42 fills, $1,035 traded.
- **Net:** $-4.51, pessimistic $-9.33. That is about $-27 per day (pessimistic $-56).
- **Hours with a positive net:** 2 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.52 | 8.41 | 12.93 | 10.48 | -0.34 | 102 |
| 20261221/01 | 3 | 21 | 2.49 | -27.84 | -25.35 | -26.68 | +0.44 | 167 |
| 20261221/02 | 3 | 6 | 0.99 | 9.62 | 10.60 | 9.97 | -0.33 | 199 |
| 20261221/03 | 3 | 3 | 0.69 | -3.38 | -2.69 | -3.10 | +0.75 | 322 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Spider-Man die in Avengers: Doomsday? | 2.42 | -2.45 | -0.03 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 0.14 | 0.00 | 0.14 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.20 | 0.50 | 0.70 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.83 | 0.00 | 0.83 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Spider-Man die in Avengers: Doomsday? | 2.42 | -2.45 | -0.03 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 0.14 | 0.00 | 0.14 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.20 | 0.50 | 0.70 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.83 | 0.00 | 0.83 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |