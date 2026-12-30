---
next: Check whether the large model keeps its accuracy in 8-bit weights
---
The study is written up and nothing is running. Pretraining on simulated cells cuts the real driving data a learned estimator needs by about 2.5 to 5 times on both cells. A carefully tuned Kalman filter still ties it at 2 to 4 real files. See [[gru-seeds]] for the last training runs and [[ekf-cold]] for the last analysis.

## What comes next

1. **8-bit accuracy.** Stored in 8-bit weights the large model would take 0.8 MB instead of 3.3 MB, but nobody has measured what that does to its error.
2. **Why the small model wins at one file.** On Panasonic the 19k model beats the 835k model by 2.7 points and there's no tested explanation.
3. **The day-long files.** The models pretrained on 2,000 cells haven't been run on the two Panasonic files of 23 and 27 hours. An older one lost to the Kalman filter there.

## Worth knowing before you trust the numbers

The Panasonic test was written down before scoring, and two of its three criteria failed as written ([[panasonic-test]]). The stronger Panasonic results came afterwards.
