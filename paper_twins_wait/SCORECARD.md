# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026122515 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 4.0 | 4.0 | 4.0 |
| Attempts / missed | 3 / 0 | 3 / 0 | 3 / 0 |
| Pairs bought / sold | 3 / 1 | 3 / 1 | 2 / 1 |
| Only one side filled (cost $) | 2 (+0.00) | 1 (+0.00) | 1 (-0.16) |
| Closed profit $ | +0.04 | +0.05 | -0.11 |
| **Profit if all is sold now $** | **+0.29** | **+0.30** | **+0.14** |
| Profit if open pairs wait for their $1 | +3.66 | +3.67 | +3.51 |
| Open pairs, cost $ | 493, 489 | 493, 489 | 493, 489 |
| Worst drop (sold now) $ | 2.19 | 2.19 | 2.35 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | +0.01 | -0.15 |
| The same without the best three hours $ | +0.00 | -0.16 |
| One-sided fills per attempt, against L | 33% against 67% | 33% against 67% |
