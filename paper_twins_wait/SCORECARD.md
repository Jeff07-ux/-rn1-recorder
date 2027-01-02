# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2027010206 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 186.2 | 186.2 | 186.2 |
| Attempts / missed | 80 / 9 | 18 / 0 | 18 / 1 |
| Pairs bought / sold | 27 / 40 | 8 / 7 | 6 / 7 |
| Only one side filled (cost $) | 41 (-5.76) | 8 (-2.97) | 6 (-1.80) |
| Closed profit $ | +3.73 | +1.90 | +3.16 |
| **Profit if all is sold now $** | **+3.73** | **+1.90** | **+3.16** |
| Profit if open pairs wait for their $1 | +3.73 | +1.90 | +3.16 |
| Open pairs, cost $ | 0, 0 | 0, 0 | 0, 0 |
| Worst drop (sold now) $ | 3.05 | 3.96 | 2.67 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | -1.82 | -0.56 |
| The same without the best three hours $ | -3.89 | -2.64 |
| One-sided fills per attempt, against L | 44% against 51% | 33% against 51% |
