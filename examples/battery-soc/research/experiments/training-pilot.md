---
name: First training
question: Does the first design improve when it sees more simulated cells?
why: If error falls with more cells, the next step is a bigger simulation
status: done
date: 2026-12-17
because_of: [sim-ranges]
chart:
  file: results/training_pilot.csv
  title: Error by number of simulated training cells
  unit: SoC RMSE after recovery, %
  x: train_cells
  y: rmse
  x_label: Simulated training cells
source: results/03_pilot_train
---
No. Error stays near 3.1 to 3.3% from 25 to 180 cells, behind the Kalman filter's 2.77% on the same windows. More data wouldn't fix it, so the design had to change.

Three problems turned up. The cap was too tight to recover from a wrong start, the correction had no memory, and the worst windows had circuit models that were badly wrong. [[correction-variants]] tests each one.
