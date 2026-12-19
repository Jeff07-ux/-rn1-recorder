# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 10 (9.1 h of data).
- **Reward:** $198.72 (pessimistic $98.92, optimistic $288.47).
- **Fill PnL** (marked to mid): $-100.31 on 230 fills, $3,738 traded.
- **Net:** $98.41, pessimistic $-1.39. That is about $260 per day (pessimistic $-4).
- **Hours with a positive net:** 6 of 10.

- **Open inventory now:** $1,011.74 across 31 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.97% (pessimistic -0.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 47 markets with about $4,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (9.1 h of data).
- **Reward:** $198.72 (pessimistic $98.92, optimistic $288.47).
- **Fill PnL** (marked to mid): $-100.31 on 230 fills, $3,738 traded.
- **Net:** $98.41, pessimistic $-1.39. That is about $260 per day (pessimistic $-4).
- **Hours with a positive net:** 6 of 10.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |
| 20261218/21 | 46 | 27 | 23.04 | -6.36 | 16.68 | 5.68 | -0.29 | 472 |
| 20261218/22 | 46 | 32 | 19.32 | 5.91 | 25.22 | 14.72 | -0.96 | 642 |
| 20261218/23 | 45 | 40 | 22.39 | 7.73 | 30.12 | 17.96 | -1.32 | 727 |
| 20261218/23 | 40 | 3 | 2.26 | -11.90 | -9.63 | -10.76 | -2.99 | 700 |
| 20261219/00 | 41 | 17 | 22.59 | 14.36 | 36.96 | 27.02 | -1.22 | 632 |
| 20261219/01 | 44 | 24 | 21.06 | -34.16 | -13.10 | -23.55 | -2.87 | 755 |
| 20261219/02 | 47 | 41 | 25.65 | -49.36 | -23.71 | -36.89 | -5.48 | 1,021 |
| 20261219/03 | 43 | 13 | 21.03 | -8.88 | 12.16 | 2.34 | -1.58 | 1,020 |
| 20261219/04 | 47 | 5 | 17.92 | -26.47 | -8.55 | -18.45 | -5.50 | 1,012 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | -22.50 | -21.78 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.31 | -10.92 | -10.61 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.82 | -11.29 | -9.47 |
| Taylor Swift pregnant by June 30, 2027? | 3.05 | -11.91 | -8.87 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.11 | -9.56 | -7.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.28 | -9.50 | -7.22 |
| Will "Rockin' Around The Christmas Tree - Brenda Lee" be the #1 US song this wee | 0.41 | -7.50 | -7.09 |
| Will JOLTS Job Openings be between 7.6M and 7.7M in November? | 0.42 | -5.50 | -5.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.59 | 0.00 | 4.59 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 2.64 | 3.00 | 5.64 |
| Will the average Ornn H100 rental price in February 2027 be above $2.60? | 5.44 | 0.84 | 6.29 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 5.83 | 1.10 | 6.93 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 11.63 | 1.88 | 13.51 |
| Will Spider-Man die in Avengers: Doomsday? | 18.90 | -1.20 | 17.70 |
| Teyonah Parris as Monica Rambeau? | 5.34 | 22.50 | 27.84 |