# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026123108 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 140.4 | 140.4 | 140.4 |
| Attempts / missed | 63 / 8 | 9 / 0 | 9 / 1 |
| Pairs bought / sold | 21 / 31 | 4 / 5 | 3 / 5 |
| Only one side filled (cost $) | 36 (-4.68) | 3 (-0.41) | 2 (-0.45) |
| Closed profit $ | +1.61 | +1.91 | +1.97 |
| **Profit if all is sold now $** | **+1.61** | **+1.91** | **+1.97** |
| Profit if open pairs wait for their $1 | +1.61 | +1.91 | +1.97 |
| Open pairs, cost $ | 0, 0 | 0, 0 | 0, 0 |
| Worst drop (sold now) $ | 2.19 | 2.19 | 2.35 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | +0.30 | +0.36 |
| The same without the best three hours $ | -1.77 | -1.72 |
| One-sided fills per attempt, against L | 33% against 57% | 22% against 57% |
