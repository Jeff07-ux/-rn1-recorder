# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026122512 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 1.0 | 1.0 | 1.0 |
| Attempts / missed | 2 / 0 | 2 / 0 | 2 / 0 |
| Pairs bought / sold | 3 / 0 | 3 / 0 | 2 / 0 |
| Only one side filled (cost $) | 1 (+0.00) | 1 (+0.00) | 1 (-0.16) |
| Closed profit $ | +0.00 | +0.00 | -0.16 |
| **Profit if all is sold now $** | **-1.66** | **-1.66** | **-1.81** |
| Profit if open pairs wait for their $1 | +3.69 | +3.69 | +3.54 |
| Open pairs, cost $ | 503, 499 | 503, 499 | 503, 499 |
| Worst drop (sold now) $ | 1.66 | 1.66 | 1.81 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | +0.00 | -0.16 |
| The same without the best three hours $ | +0.00 | +0.00 |
| One-sided fills per attempt, against L | 50% against 50% | 50% against 50% |
