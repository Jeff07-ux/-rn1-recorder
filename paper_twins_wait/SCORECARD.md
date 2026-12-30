# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026123010 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 118.5 | 118.5 | 118.5 |
| Attempts / missed | 46 / 7 | 7 / 0 | 7 / 1 |
| Pairs bought / sold | 16 / 21 | 3 / 4 | 2 / 4 |
| Only one side filled (cost $) | 27 (-3.35) | 2 (-0.12) | 1 (-0.16) |
| Closed profit $ | +1.78 | +2.18 | +2.24 |
| **Profit if all is sold now $** | **+1.78** | **+2.18** | **+2.24** |
| Profit if open pairs wait for their $1 | +1.78 | +2.18 | +2.24 |
| Open pairs, cost $ | 0, 0 | 0, 0 | 0, 0 |
| Worst drop (sold now) $ | 2.19 | 2.19 | 2.35 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | +0.40 | +0.46 |
| The same without the best three hours $ | -1.46 | -1.40 |
| One-sided fills per attempt, against L | 29% against 59% | 14% against 59% |
