# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 16 (13.3 h of data).
- **Reward:** $39.75 (pessimistic $19.77, optimistic $54.17).
- **Fill PnL** (marked to mid): $40.27 on 85 fills, $1,826 traded.
- **Net:** $80.01, pessimistic $60.04. That is about $145 per day (pessimistic $109).
- **Hours with a positive net:** 9 of 16.

- **Open inventory now:** $293.66 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $74.08, pessimistic $54.11. Inventory at liquidation $287.73 against $293.66 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +16.00% (pessimistic +12.01%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 16 (13.3 h of data).
- **Reward:** $39.75 (pessimistic $19.77, optimistic $54.17).
- **Fill PnL** (marked to mid): $40.27 on 85 fills, $1,826 traded.
- **Net:** $80.01, pessimistic $60.04. That is about $145 per day (pessimistic $109).
- **Hours with a positive net:** 9 of 16.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 5 | 3 | 3.67 | -0.19 | 3.49 | 1.49 | +0.74 | 19 |
| 20261220/13 | 4 | 8 | 1.86 | 3.25 | 5.11 | 3.98 | -1.82 | 85 |
| 20261220/17 | 4 | 0 | 0.35 | 0.00 | 0.35 | 0.16 | +nan | 85 |
| 20261220/18 | 4 | 4 | 3.43 | -3.91 | -0.49 | -1.89 | -1.78 | 2 |
| 20261220/19 | 4 | 1 | 2.39 | -2.19 | 0.20 | -1.21 | -2.00 | 34 |
| 20261220/20 | 4 | 5 | 4.47 | 5.40 | 9.87 | 7.45 | +0.50 | 57 |
| 20261220/21 | 4 | 1 | 4.35 | 0.10 | 4.45 | 2.20 | +0.50 | 104 |
| 20261220/22 | 3 | 5 | 3.19 | -12.63 | -9.44 | -10.95 | +1.08 | 106 |
| 20261220/23 | 4 | 1 | 1.19 | -3.86 | -2.67 | -3.28 | -1.50 | 104 |
| 20261220/23 | 5 | 5 | 5.91 | -12.36 | -6.45 | -8.43 | -6.21 | 193 |
| 20261221/00 | 4 | 12 | 3.40 | 60.12 | 63.52 | 61.58 | -0.34 | 117 |
| 20261221/01 | 4 | 22 | 2.59 | 3.63 | 6.22 | 4.85 | +0.39 | 204 |
| 20261221/02 | 3 | 6 | 0.89 | 14.49 | 15.37 | 14.82 | -0.33 | 242 |
| 20261221/03 | 4 | 2 | 0.73 | -7.39 | -6.65 | -7.09 | +0.50 | 286 |
| 20261221/04 | 5 | 6 | 0.57 | -2.30 | -1.73 | -2.07 | -0.91 | 190 |
| 20261221/04 | 6 | 4 | 0.77 | -1.90 | -1.13 | -1.57 | +0.59 | 294 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.38 | -4.36 | -3.98 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 5.06 | -5.04 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.42 | 0.00 | 0.42 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.48 | 0.00 | 0.48 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.29 | 0.69 | 0.98 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.34 | 0.97 | 1.31 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.55 | 0.00 | 2.55 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.57 | 0.00 | 3.57 |
| Will Spider-Man die in Avengers: Doomsday? | 16.59 | 56.34 | 72.93 |