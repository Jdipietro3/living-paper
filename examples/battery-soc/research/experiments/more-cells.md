---
name: More simulated cells
question: How many simulated cells are worth generating?
why: Simulation is cheap, so more of it might replace real data entirely
status: done
date: 2026-12-19
because_of: [first-curve]
chart:
  file: results/simulated_cells.csv
  title: Error by number of simulated cells
  unit: SoC RMSE after 20 minutes, %
  x: sim_cells
  y: mean
  scale: log
  group: budget
  panel: cell
  x_label: Simulated cells
source: results/15_scaling_summary
---
About 2,000. With no real data the error keeps falling up to 10,000 cells on HG2, but once the model is fine-tuned there's no gain past 2,000.

The points at 200 and 2,000 cells average three seeds and the others are one seed. Every model trained for the same 6,000 steps, so larger sets were seen fewer times. That makes this a rough answer.

Mixing six battery chemistries into the simulation didn't help after fine-tuning either.
