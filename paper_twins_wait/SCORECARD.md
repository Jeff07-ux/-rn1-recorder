# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026123114 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 146.4 | 146.4 | 146.4 |
| Attempts / missed | 67 / 8 | 10 / 0 | 10 / 1 |
| Pairs bought / sold | 24 / 32 | 5 / 5 | 3 / 5 |
| Only one side filled (cost $) | 37 (-4.80) | 4 (-1.98) | 3 (-0.85) |
| Closed profit $ | +1.54 | +0.34 | +1.56 |
| **Profit if all is sold now $** | **+0.73** | **+0.33** | **+1.56** |
| Profit if open pairs wait for their $1 | +4.12 | +0.36 | +1.56 |
| Open pairs, cost $ | 301, 298 | 2, 2 | 0, 0 |
| Worst drop (sold now) $ | 2.19 | 2.19 | 2.35 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | -0.39 | +0.84 |
| The same without the best three hours $ | -2.47 | -1.24 |
| One-sided fills per attempt, against L | 40% against 55% | 30% against 55% |
