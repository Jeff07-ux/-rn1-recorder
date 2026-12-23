# Small and spread: replay, $1,000 each

45 hours, 20261221/16 to 20261223/14 UTC. No real orders. Rules: small_spread.py.

| Account | Markets an hour | Fills | Reward $ | Pessimistic reward $ | Fill result $ | Net if sold $ | Pessimistic $ (error) | First half | Second half | Worst drop $ | Worst market $ | Stock at end $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ctrl | 13 | 434 | 199.44 | 82.10 | -228.11 | -65.51 | -182.85 (67) | -146.22 | -36.63 | 193.05 | -31.77 | 407 |
| small_pools | 13 | 145 | 169.55 | 78.03 | -161.52 | -12.22 | -103.73 (99) | -81.81 | -21.93 | 122.53 | -16.83 | 511 |
| min_size | 34 | 433 | 113.77 | 42.13 | -87.82 | -5.60 | -77.24 (41) | -60.92 | -16.32 | 77.24 | -15.27 | 556 |
| spread | 50 | 335 | 149.62 | 59.62 | -158.08 | -22.36 | -112.36 (39) | -49.06 | -63.30 | 134.03 | -18.79 | 328 |
| spread_2back | 50 | 251 | 72.86 | 29.79 | -125.83 | -71.40 | -114.48 (57) | -51.42 | -63.05 | 157.55 | -11.53 | 449 |

Pessimistic result minus ctrl (error):

- small_pools: +79.12 (113)
- min_size: +105.61 (91)
- spread: +70.50 (78)
- spread_2back: +68.38 (79)
