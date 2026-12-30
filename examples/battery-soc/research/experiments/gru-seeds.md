---
name: Small model, three seeds
question: Is the small model's lead at one real file real, or one lucky seed?
why: The headline for the 19k model rested on a single pretraining run
status: done
date: 2026-12-20
because_of: [learning-curve]
chart:
  kind: bar
  file: results/gru_seeds.csv
  title: Error with one real file, by pretraining seed
  unit: SoC RMSE after 20 minutes, %
  x: seed
  y: rmse
  panel: cell
source: results/05l_gru_seeds
---
The first seed was the luckiest on Panasonic, at 3.68% against 4.94% and 4.95%. The small model still has the lowest average at one file on both cells, but its Panasonic lead over the Kalman filter is no longer clear (1.75 points, interval from 4.18 ahead to 0.35 behind).

This took 120 fine-tunes, which is 3 seeds, 4 file counts, 5 random picks and 2 cells.
