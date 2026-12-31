# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026123120 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 152.4 | 152.4 | 152.4 |
| Attempts / missed | 79 / 9 | 17 / 0 | 17 / 1 |
| Pairs bought / sold | 27 / 39 | 8 / 6 | 6 / 6 |
| Only one side filled (cost $) | 41 (-5.76) | 8 (-2.97) | 6 (-1.80) |
| Closed profit $ | +3.50 | +1.57 | +2.84 |
| **Profit if all is sold now $** | **+3.29** | **+1.37** | **+2.64** |
| Profit if open pairs wait for their $1 | +3.94 | +2.16 | +3.41 |
| Open pairs, cost $ | 85, 85 | 104, 103 | 102, 101 |
| Worst drop (sold now) $ | 3.05 | 3.96 | 2.67 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | -1.92 | -0.65 |
| The same without the best three hours $ | -3.99 | -2.73 |
| One-sided fills per attempt, against L | 47% against 52% | 35% against 52% |
