# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026122802 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 62.7 | 62.7 | 62.7 |
| Attempts / missed | 36 / 4 | 6 / 0 | 6 / 0 |
| Pairs bought / sold | 13 / 18 | 3 / 4 | 2 / 4 |
| Only one side filled (cost $) | 23 (-2.95) | 1 (+0.00) | 1 (-0.16) |
| Closed profit $ | +1.79 | +2.30 | +2.24 |
| **Profit if all is sold now $** | **+1.51** | **+2.30** | **+2.24** |
| Profit if open pairs wait for their $1 | +1.86 | +2.30 | +2.24 |
| Open pairs, cost $ | 9, 9 | 0, 0 | 0, 0 |
| Worst drop (sold now) $ | 2.19 | 2.19 | 2.35 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | +0.79 | +0.73 |
| The same without the best three hours $ | -1.07 | -1.13 |
| One-sided fills per attempt, against L | 17% against 64% | 17% against 64% |
