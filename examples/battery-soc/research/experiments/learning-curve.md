---
name: Final learning curve
question: How much real data does pretraining save, and does it beat a tuned Kalman filter?
why: This is the main question of the study
status: done
date: 2026-12-20
because_of: [more-cells, two-branch-ekf, panasonic-test]
chart:
  file: results/learning_curve.csv
  title: Error by number of real files
  unit: SoC RMSE after 20 minutes, %, with 95% intervals
  x: n_files
  y: mean
  low: lo
  high: hi
  scale: log
  group: method
  panel: cell
  x_label: Real drive files
  series: {pretrained: "Pretrained, 835k", scratch: "From scratch, 835k", best_ekf: Best Kalman filter, gru_head: "Pretrained, 19k", fnn: Published network}
source: [paper/figures/curve.csv, results/14_panasonic_summary]
---
Pretraining on simulated cells cuts the real files needed by about 2.5 to 5 times. The Kalman filter ties the large model at 2 to 4 files, and the large model is ahead at 8.

![Error on every test drive](research/visuals/drive-errors.html)

At 8 files the large model beats the Kalman filter on 10 of the 16 HG2 drives and 12 of the 13 Panasonic ones. On Panasonic the filter's average is pulled up by one drive, US06 at −20 °C, where its error is 12.8%. Its median is 2.5%, against 1.5% for the large model.

"Pretrained" always means pretrained on simulated cells and then fine-tuned on the number of real files shown. "From scratch" is the same model trained only on those real files. The pretrained lines average three pretraining seeds.

| Pretrained on | Files from scratch to match it, HG2 | Panasonic |
|---|---|---|
| 1 file | 4.0 | 2.4 |
| 2 files | 5.6 | 6.9 |
| 4 files | 20.7 | 12.5 |
| 8 files | 33.7 | 24.0 |

With every real file available, pretraining is worth 0.26 points on HG2 (0.89% against 1.15%) and nothing on Panasonic (1.86% against 1.67%). The Kalman filter's 7.49% at one HG2 file comes mostly from one random pick where its circuit fit failed. Without that pick the two are level.
