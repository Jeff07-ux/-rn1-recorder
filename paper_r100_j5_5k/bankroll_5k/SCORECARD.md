# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $112.30 (pessimistic $45.58, optimistic $162.48).
- **Fill PnL** (marked to mid): $-47.46 on 72 fills, $2,156 traded.
- **Net:** $64.84, pessimistic $-1.88. That is about $140 per day (pessimistic $-4).
- **Hours with a positive net:** 10 of 13.

- **Open inventory now:** $1,303.74 across 25 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $29.53, pessimistic $-37.19. Inventory at liquidation $1,268.43 against $1,303.74 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.30% (pessimistic -0.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $112.30 (pessimistic $45.58, optimistic $162.48).
- **Fill PnL** (marked to mid): $-47.46 on 72 fills, $2,156 traded.
- **Net:** $64.84, pessimistic $-1.88. That is about $140 per day (pessimistic $-4).
- **Hours with a positive net:** 10 of 13.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |
| 20261219/18 | 37 | 12 | 9.10 | -10.89 | -1.79 | -7.19 | -0.09 | 657 |
| 20261219/19 | 36 | 10 | 12.08 | -21.34 | -9.27 | -18.26 | -0.31 | 738 |
| 20261219/20 | 36 | 2 | 10.14 | 2.28 | 12.42 | 7.08 | +0.38 | 787 |
| 20261219/21 | 38 | 3 | 7.79 | -1.80 | 5.99 | 1.47 | +1.60 | 861 |
| 20261219/21 | 37 | 3 | 5.01 | -3.05 | 1.96 | -0.90 | -0.11 | 909 |
| 20261219/22 | 36 | 0 | 8.92 | 4.84 | 13.75 | 8.61 | +nan | 914 |
| 20261219/23 | 33 | 1 | 7.78 | -2.97 | 4.81 | 0.55 | +0.50 | 923 |
| 20261220/00 | 37 | 11 | 7.25 | -6.38 | 0.88 | -3.24 | -1.04 | 1,183 |
| 20261220/01 | 37 | 7 | 8.02 | -23.46 | -15.45 | -20.16 | -3.35 | 1,304 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| US x Iran effective ceasefire continues through December 25, 2026? | 2.26 | -12.00 | -9.74 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.48 | -9.50 | -9.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -8.50 | -8.14 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 1.38 | -4.88 | -3.50 |
| Will the average Ornn H100 rental price in January 2027 be above $2.90? | 0.50 | -3.00 | -2.50 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 1.28 | -3.76 | -2.48 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 1.37 | -3.28 | -1.90 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 1.24 | 3.36 | 4.60 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 5.33 | 0.00 | 5.33 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 3.00 | 2.85 | 5.85 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.85 | 1.23 | 8.08 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 12.02 | -0.08 | 11.95 |
| Will Spider-Man die in Avengers: Doomsday? | 8.73 | 3.32 | 12.05 |