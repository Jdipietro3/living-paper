---
name: Fine-tuning only the GRU
question: Is it better to fine-tune the whole model or just the GRU at the end?
why: With one or two files, changing fewer weights could prevent overfitting
status: done
date: 2026-12-18
because_of: [first-curve]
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
  series: {pretrained: Whole model, pretrained_head: GRU only}
source: results/05e_head_only
---
Just the GRU is better with very little data. At one file it scores 2.47% against 3.89% on HG2 and 7.61% against 9.21% on Panasonic. By 8 files the whole model is ahead on both cells.

The GRU and output layer hold 37,889 of the 835,000 weights. Both curves use the first pretrained model, with 200 simulated cells and one seed. The final results fine-tune everything.
