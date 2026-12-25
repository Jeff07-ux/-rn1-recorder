# Oracle3 constraint scan, Polymarket sports, paper only

2026-12-25T03:11:00+00:00 to 2026-12-25T09:35:14+00:00 UTC. No real orders.

- Order book sweeps: 2,150; basket checks: 686,760
- Failed batches: 0 of 72
- Last batch: 288 markets, 268 deep enough, 322 relations
- Different baskets with an edge before fees: 10; after fees: 3
- Paper trades: 0, settled: 0, expected $0.00, actual $0.00

| Time | Game | Relation | Basket | Cost | Gross | Fees | Net | Sweeps seen | Paper order |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-25T04:06 | Texans vs. Eagles | implication | Eagles [Spread: Texans (-8.5)] @ 0.956 + Texans [Spread: Texans (-7.5)] @ 0.036 | $99.20 | $0.80 | $0.38 | $0.42 | 3 | No (edge gone on re-check) |
| 2026-12-25T04:06 | Texans vs. Eagles | implication | Eagles [Spread: Texans (-10.5)] @ 0.988 + Texans [Spread: Texans (-9.5)] @ 0.009 | $99.70 | $0.30 | $0.10 | $0.20 | 2 | No (market 7837748: size over 20% of depth (100 of 238 contracts)) |
| 2026-12-25T04:06 | Texans vs. Eagles | implication | Eagles [Spread: Texans (-10.5)] @ 0.988 + Texans [Spread: Texans (-7.5)] @ 0.01 | $99.80 | $0.20 | $0.11 | $0.09 | 1 | No (market 7837748: size over 20% of depth (100 of 238 contracts)) |

Closest basket so far, net per $100:
- event_sum: $-1.21
- exclusivity: $-0.95
- implication: $0.42
