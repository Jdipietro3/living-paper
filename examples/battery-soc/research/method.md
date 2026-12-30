The model counts current to track charge, then adds a small learned correction every 10 seconds. It learns that correction on 2,000 simulated cells and is then fine-tuned on a few real drives.

![Training runs from simulated cells to pretraining, fine-tuning and testing. Each step combines a transformer, a GRU, a capped correction and the coulomb count.](research/figures/method.png)

## The model

**Coulomb count plus correction.** With the correction at zero, the model is exactly a current counter, so it starts from something sensible and its estimate can't jump.

**Transformer.** It reads the last 10 minutes of voltage, current and temperature in 10-second pieces. It has 4 layers and makes up most of the 835,000 parameters.

**GRU.** This is a small recurrent network that carries a memory from step to step. It sees the transformer's output, the last estimate, and the gap between the measured voltage and the voltage that estimate implies. Its job is to tell a voltage gap that has lasted for ten minutes, which suggests the estimate is wrong, from one caused by the last burst of acceleration. The idea comes from [[revach2022]] and the test is in [[correction-variants]].

**The cap.** The correction is limited to 0.2% of charge per second. A cap is what stops one bad prediction from moving the estimate far. The first value, 0.05%, was so tight that a 30% wrong start took 10 minutes to fix, and even a perfect model scored 5.06%.

**Small version.** Without the transformer, the GRU alone has 19,000 parameters. It can be pretrained and fine-tuned the same way.

## Training

| Stage | Data | Steps | Learning rate |
|---|---|---|---|
| Pretraining | 2,000 simulated cells, 8,225 usable runs | 6,000 | 3e-4 |
| Fine-tuning | 1, 2, 4 or 8 real drive files | 500 | 1e-4 |
| From scratch, for comparison | The same real files | 1,500 | 3e-4 |

Fine-tuning updates every weight. It isn't LoRA. Updating only the GRU was tested too, in [[head-only]].

Every training window starts up to 30% wrong and gets fresh sensor errors, so the model learns to recover and not only to track.

## What it is compared with

- **From scratch.** The same model on the same real files with no pretraining. This is the comparison that shows what simulation adds.
- **Kalman filter (EKF).** Fitted on the same real files. We report the better of a one-branch and a two-branch version for each cell and file count, which favours the filter.
- **Published feedforward network (FNN).** From [[vidal2020]], trained on the same files.
- **Coulomb counting.** Current only, with no correction.

## The test

| | LG HG2 | Panasonic |
|---|---|---|
| Test files | 16 | 13 |
| Files to draw training data from | 48 | 33 |

A drive file is one recorded discharge under a driving pattern, about 2 hours long, with voltage, current and temperature. The test files are every drive at 0 °C plus the aggressive US06 drive at the other temperatures. They were fixed before any result.

**Score.** RMSE of the charge estimate after the first 20 minutes, averaged over starts that are correct, 20 points high and 20 points low. Lower is better.

**Why so many fine-tunes.** With one or two files, the result depends heavily on which files you happened to pick. So each file count is repeated with 5 random picks. Four file counts, 5 picks and 2 methods makes 40 fine-tunes for each cell. Repeating a pretrained model with 3 pretraining seeds takes 60 for each cell.

**Intervals.** 95% bootstrap over test files and random picks. They treat the test sets as larger than they are, so read them as a guide.

## What changed, and why

| Date | Change | Reason |
|---|---|---|
| Dec 17 | Simulated cells made less resistive | Real HG2 cells sat at the bottom edge of the first simulated range, see [[sim-ranges]] |
| Dec 17 | Cap raised from 0.05% to 0.2% per second | Recovery from a wrong start was too slow, see [[correction-variants]] |
| Dec 17 | GRU added to the correction | The version without memory confused lasting voltage errors with wrong charge |
| Dec 17 | Circuit features and voltage loss removed | A badly fitted circuit was 167 mV off in the worst windows |
| Dec 18 | "Physics-informed" dropped from the name | The physics losses were switched off, so the name overstated it |
| Dec 19 | Two-branch Kalman filter added | Our literature review asked for it, see [[two-branch-ekf]] |
| Dec 19 | A run on 10,000 cells for 18,000 steps cancelled | Outside reviewers preferred controls, and three were added |
| Dec 20 | Three pretraining seeds for the small model | One seed was carrying the headline, see [[gru-seeds]] |
