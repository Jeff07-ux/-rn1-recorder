# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 15 (13.2 h of data).
- **Reward:** $20.61 (pessimistic $9.11, optimistic $31.07).
- **Fill PnL** (marked to mid): $-53.43 on 88 fills, $1,957 traded.
- **Net:** $-32.82, pessimistic $-44.32. That is about $-60 per day (pessimistic $-81).
- **Hours with a positive net:** 4 of 15.

- **Open inventory now:** $104.11 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-38.74, pessimistic $-50.24. Inventory at liquidation $98.19 against $104.11 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -6.56% (pessimistic -8.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 15 (13.2 h of data).
- **Reward:** $20.61 (pessimistic $9.11, optimistic $31.07).
- **Fill PnL** (marked to mid): $-53.43 on 88 fills, $1,957 traded.
- **Net:** $-32.82, pessimistic $-44.32. That is about $-60 per day (pessimistic $-81).
- **Hours with a positive net:** 4 of 15.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.52 | 8.41 | 12.93 | 10.48 | -0.34 | 102 |
| 20261221/01 | 3 | 21 | 2.49 | -27.84 | -25.35 | -26.68 | +0.44 | 167 |
| 20261221/02 | 3 | 6 | 0.99 | 9.62 | 10.60 | 9.97 | -0.33 | 199 |
| 20261221/03 | 3 | 3 | 0.69 | -3.38 | -2.69 | -3.10 | +0.75 | 322 |
| 20261221/04 | 3 | 7 | 0.35 | -4.71 | -4.37 | -4.56 | -0.88 | 197 |
| 20261221/04 | 4 | 3 | 0.77 | -1.61 | -0.84 | -1.29 | -0.49 | 252 |
| 20261221/05 | 3 | 8 | 2.26 | -4.66 | -2.40 | -3.62 | -1.48 | 217 |
| 20261221/06 | 3 | 2 | 1.32 | -9.33 | -8.01 | -8.80 | -11.00 | 253 |
| 20261221/07 | 4 | 8 | 2.28 | -7.10 | -4.82 | -6.04 | -3.41 | 256 |
| 20261221/08 | 4 | 10 | 2.23 | -6.15 | -3.92 | -5.07 | -4.10 | 339 |
| 20261221/09 | 2 | 3 | 1.04 | -4.30 | -3.26 | -3.86 | -0.50 | 279 |
| 20261221/10 | 3 | 0 | 0.06 | -0.36 | -0.30 | -0.33 | +nan | 279 |
| 20261221/10 | 4 | 0 | 0.60 | -4.29 | -3.69 | -4.07 | +nan | 275 |
| 20261221/11 | 2 | 2 | 0.36 | 0.84 | 1.19 | 0.98 | -0.00 | 122 |
| 20261221/12 | 3 | 3 | 0.66 | 1.44 | 2.10 | 1.66 | -0.50 | 104 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.34 | -16.92 | -13.58 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will India’s Unemployment Rate increase in December? | 1.58 | -3.35 | -1.77 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.19 | -1.89 | -1.69 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 3.45 | -4.73 | -1.28 |
| Will PPI YoY be 5.2% or less in December? | 0.02 | 0.00 | 0.02 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 0.04 | 0.00 | 0.04 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.15 | 0.00 | 0.15 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.17 | 0.00 | 0.17 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.42 | 0.00 | 0.42 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.63 | 0.00 | 0.63 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.16 | 0.00 | 1.16 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Spider-Man die in Avengers: Doomsday? | 3.82 | -1.15 | 2.67 |