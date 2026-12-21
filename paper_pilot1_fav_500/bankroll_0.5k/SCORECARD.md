# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $7.89 (pessimistic $3.54, optimistic $11.62).
- **Fill PnL** (marked to mid): $-12.19 on 41 fills, $1,034 traded.
- **Net:** $-4.30, pessimistic $-8.65. That is about $-26 per day (pessimistic $-52).
- **Hours with a positive net:** 2 of 4.

- **Open inventory now:** $321.98 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-11.29, pessimistic $-15.64. Inventory at liquidation $314.99 against $321.98 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.86% (pessimistic -1.73%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $7.89 (pessimistic $3.54, optimistic $11.62).
- **Fill PnL** (marked to mid): $-12.19 on 41 fills, $1,034 traded.
- **Net:** $-4.30, pessimistic $-8.65. That is about $-26 per day (pessimistic $-52).
- **Hours with a positive net:** 2 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.33 | 8.41 | 12.74 | 10.40 | -0.34 | 102 |
| 20261221/01 | 3 | 20 | 2.41 | -26.84 | -24.43 | -25.72 | +0.55 | 167 |
| 20261221/02 | 3 | 6 | 0.61 | 9.62 | 10.22 | 9.83 | -0.33 | 199 |
| 20261221/03 | 3 | 3 | 0.53 | -3.38 | -2.84 | -3.17 | +0.75 | 322 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 0.05 | 0.00 | 0.05 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.25 | 0.00 | 0.25 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.39 | 0.00 | 0.39 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.20 | 0.50 | 0.70 |
| Will Spider-Man die in Avengers: Doomsday? | 2.35 | -1.45 | 0.89 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 0.05 | 0.00 | 0.05 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.25 | 0.00 | 0.25 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.39 | 0.00 | 0.39 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.20 | 0.50 | 0.70 |
| Will Spider-Man die in Avengers: Doomsday? | 2.35 | -1.45 | 0.89 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |