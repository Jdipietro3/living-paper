---
name: First learning curve
question: Does pretraining help on the real HG2 cell?
why: First check of the main idea on real drives, with 200 simulated cells and one pretraining seed
status: superseded
superseded_by: learning-curve
date: 2026-12-18
because_of: [correction-variants]
chart:
  file: results/first_backbone.csv
  title: Error by number of real files
  unit: SoC RMSE after 20 minutes, %, with 95% intervals
  x: n_files
  y: mean
  low: ci_low
  high: ci_high
  scale: log
  group: method
  panel: cell
  x_label: Real drive files
  series: {pretrained: "Pretrained, 200 cells", scratch: From scratch, ekf_tsched: One-branch Kalman filter}
source: results/10_summary
---
Yes. With one file the pretrained model scored 3.89% and the same model from scratch 9.14%. This rests on one pretraining seed and too few simulated cells, so use the final version instead.
