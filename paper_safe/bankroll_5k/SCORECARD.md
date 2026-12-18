# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $46.50 (pessimistic $23.77, optimistic $70.04).
- **Fill PnL** (marked to mid): $2.44 on 55 fills, $789 traded.
- **Net:** $48.94, pessimistic $26.21. That is about $587 per day (pessimistic $314).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $472.20 across 8 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.98% (pessimistic +0.52%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 46 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $46.50 (pessimistic $23.77, optimistic $70.04).
- **Fill PnL** (marked to mid): $2.44 on 55 fills, $789 traded.
- **Net:** $48.94, pessimistic $26.21. That is about $587 per day (pessimistic $314).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |
| 20261218/21 | 46 | 27 | 23.04 | -6.36 | 16.68 | 5.68 | -0.29 | 472 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 2.75 | -14.60 | -11.85 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.47 | -7.37 | -6.90 |
| Taylor Swift pregnant by June 30, 2027? | 0.48 | -1.50 | -1.02 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.31 | -0.89 | -0.57 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | 0.00 | 0.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.18 | 0.00 | 0.18 |
| Will "Trinity: Season 1" be the #2 global Netflix show this week? | 1.52 | 0.00 | 1.52 |
| Will the Bank of Israel decrease the Bank of Israel Interest Rate by 25 bps at t | 1.62 | 0.00 | 1.62 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.72 | 0.00 | 1.72 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.96 | 0.88 | 1.84 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 2.04 | 0.00 | 2.04 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 1.65 | 3.36 | 5.01 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Will Spider-Man die in Avengers: Doomsday? | 3.81 | 11.46 | 15.27 |