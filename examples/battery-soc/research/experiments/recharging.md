---
name: Recharging
question: Does the estimate survive a recharge between drives?
why: Every test so far was a single discharge, and a real car gets plugged in
status: done
date: 2026-12-18
chart:
  kind: bar
  file: results/recharging.csv
  title: Error over drive, recharge and drive
  unit: SoC RMSE, %
  x: method
  y: rmse
source: results/06_recharging
---
Yes. Over 14 real sequences of about 5 hours, both pretrained models score 2.2% with no real training data. The Kalman filter scores 2.9%.

Pretraining on charging data made no difference on these real sequences, though it helped a lot on simulated ones (1.7% against 4.4%). The Kalman filter in the first run used a fixed circuit, which was unfair to it, so it was replaced with the temperature-scheduled one.
