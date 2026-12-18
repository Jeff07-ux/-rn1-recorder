# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $25.19 (pessimistic $10.48, optimistic $33.10).
- **Fill PnL** (marked to mid): $-8.38 on 33 fills, $805 traded.
- **Net:** $16.81, pessimistic $2.11. That is about $403 per day (pessimistic $51).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $631.45 across 10 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.34% (pessimistic +0.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $3,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $25.19 (pessimistic $10.48, optimistic $33.10).
- **Fill PnL** (marked to mid): $-8.38 on 33 fills, $805 traded.
- **Net:** $16.81, pessimistic $2.11. That is about $403 per day (pessimistic $51).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 30 | 33 | 25.19 | -8.38 | 16.81 | 2.11 | -0.50 | 631 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 0.62 | -12.60 | -11.98 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 1.63 | -7.30 | -5.67 |
| Will Vesna Spasojević Brkić be the next Prime Minister of Serbia? | 0.28 | -1.10 | -0.82 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.37 | -1.00 | -0.63 |
| Will "The Murder of JonBenét Ramsey: Limited Series" be the top US Netflix show  | 0.10 | 0.00 | 0.10 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.12 | 0.00 | 0.12 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 0.16 | 0.00 | 0.16 |
| Will Loki die in Avengers: Doomsday? | 1.38 | -1.14 | 0.24 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.02 | 0.00 | 1.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 1.08 | 0.00 | 1.08 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 1.51 | 0.00 | 1.51 |
| Will the 10-year Japanese government bond yield on the last reported day of 2026 | 1.70 | 0.00 | 1.70 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 1.82 | -0.05 | 1.77 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 2.26 | 0.00 | 2.26 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.21 | 3.20 | 3.41 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 0.55 | 14.06 | 14.60 |