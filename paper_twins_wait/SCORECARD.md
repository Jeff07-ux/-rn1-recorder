# Twin markets: does waiting 1 second help? Three paper accounts of $500

No real orders. Hours 2026122512 to 2026122821 UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.

| | L: live rules | A: gap at least 1 s old | B: 1 s old, one side first |
|---|---|---|---|
| Hours | 81.7 | 81.7 | 81.7 |
| Attempts / missed | 42 / 5 | 7 / 0 | 7 / 1 |
| Pairs bought / sold | 15 / 20 | 3 / 4 | 2 / 4 |
| Only one side filled (cost $) | 26 (-3.06) | 2 (-0.12) | 1 (-0.16) |
| Closed profit $ | +2.06 | +2.18 | +2.24 |
| **Profit if all is sold now $** | **+2.06** | **+2.18** | **+2.24** |
| Profit if open pairs wait for their $1 | +2.06 | +2.18 | +2.24 |
| Open pairs, cost $ | 0, 0 | 0, 0 | 0, 0 |
| Worst drop (sold now) $ | 2.19 | 2.19 | 2.35 |

| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |
|---|---|---|
| Ahead of L, sold now $ | +0.12 | +0.17 |
| The same without the best three hours $ | -1.74 | -1.69 |
| One-sided fills per attempt, against L | 29% against 62% | 14% against 62% |
