# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026123116 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 148.4 | 148.4 | 148.4 |
| Attempts / missed | 73 / 9 | 14 / 0 | 14 / 1 |
| Pairs bought / sold | 27 / 34 | 8 / 6 | 6 / 6 |
| Only one side filled (cost $) | 40 (-4.80) | 5 (-1.98) | 3 (-0.85) |
| Closed profit $ | +2.48 | +2.55 | +3.79 |
| **Profit if all is sold now $** | **-0.76** | **-1.66** | **-0.43** |
| Profit if open pairs wait for their $1 | +5.55 | +3.14 | +4.36 |
| Open pairs, cost $ | 394, 391 | 104, 103 | 102, 101 |
| Worst drop (sold now) $ | 3.05 | 3.96 | 2.67 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | -0.91 | +0.33 |
| The same without the best three hours $ | -2.98 | -1.75 |
| One-sided fills per attempt, against L | 36% against 55% | 21% against 55% |
