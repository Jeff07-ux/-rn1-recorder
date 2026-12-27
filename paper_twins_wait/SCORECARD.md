# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026122722 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 58.8 | 58.8 | 58.8 |
| Attempts / missed | 19 / 3 | 6 / 0 | 6 / 0 |
| Pairs bought / sold | 7 / 7 | 3 / 4 | 2 / 4 |
| Only one side filled (cost $) | 11 (-1.94) | 1 (+0.00) | 1 (-0.16) |
| Closed profit $ | +0.81 | +2.30 | +2.24 |
| **Profit if all is sold now $** | **+0.81** | **+2.30** | **+2.24** |
| Profit if open pairs wait for their $1 | +0.81 | +2.30 | +2.24 |
| Open pairs, cost $ | 0, 0 | 0, 0 | 0, 0 |
| Worst drop (sold now) $ | 2.19 | 2.19 | 2.35 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | +1.49 | +1.43 |
| The same without the best three hours $ | -0.28 | -0.34 |
| One-sided fills per attempt, against L | 17% against 58% | 17% against 58% |
