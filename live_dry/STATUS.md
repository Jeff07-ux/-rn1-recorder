# Live engine, dry run (no orders sent)

Updated 2026-12-20 19:00 UTC. Ranking from paper hour 50658911138:20261220/17. Feed: 28 tokens.

## pilot1: $500, pools paying at least $100 a day, inventory cap 50% + exit (paper twin `paper_pilot1_fix_500`)

- Now: 5 markets (3 picked), 0 open orders, $0 reserved, shadow USDC $356.42, inventory $148.14 at mid.
- Invalid placements so far: {'size_decimals': 1}.
- Booked hours: 4 (3.9 h). Reward $14.63 (pessimistic $6.10), shadow fill PnL $4.57, net $19.20. Places 289, cancels 269.

## pilot2: $1k, jump guard 5c, inventory cap 50% + exit (paper twin `paper_jump5_fix_1k`)

- Now: 12 markets (8 picked), 0 open orders, $0 reserved, shadow USDC $833.45, inventory $176.28 at mid.
- Invalid placements so far: {'size_decimals': 65}.
- Booked hours: 4 (3.9 h). Reward $22.94 (pessimistic $10.60), shadow fill PnL $9.73, net $32.66. Places 1489, cancels 1441.
