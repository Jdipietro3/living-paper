---
name: Stronger Kalman filter
question: Was the Kalman filter we compare against too weak?
why: Our literature review reported that one circuit branch isn't enough in the cold
status: done
date: 2026-12-19
because_of: [lyu2026]
source: results/01c_ekf_2rc
---
On Panasonic, yes. Adding a second, slower branch took it from 8.25% to 6.27% at one file and from 4.76% to 3.10% at four. On HG2 the one-branch filter stays better up to 4 files.

| Real files | HG2, one branch | HG2, two | Panasonic, one branch | Panasonic, two |
|---|---|---|---|---|
| 1 | 7.49 | 8.56 | 8.25 | 6.27 |
| 2 | 2.17 | 2.99 | 4.64 | 3.82 |
| 4 | 1.89 | 2.36 | 4.76 | 3.10 |
| 8 | 2.36 | 2.00 | 4.06 | 3.88 |

The HG2 result agrees with [[tran2021]], where one branch was the best fit for this chemistry.

Since then we always report whichever of the two is better. The choice is made on test results, which favours the filter.
