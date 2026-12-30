---
name: Correction design
question: What was holding the first design back?
why: The flat curve pointed at the design, so each suspect was changed on its own
status: done
date: 2026-12-17
because_of: [training-pilot, revach2022]
chart:
  kind: bar
  file: results/correction_variants.csv
  title: Error on held-out simulated cells
  unit: SoC RMSE over the whole window, %
  x: variant
  y: rmse
source: results/03b_pilot_variants
---
The cap mattered most. Raising it from 0.05% to 0.2% per second took error from 6.15% to 4.34%. Adding the GRU and removing the circuit features brought it to 3.77%.

After the model has had time to recover from a wrong start, the last version scores 1.95% and the Kalman filter 2.77%. Over the whole window the filter is still ahead, because it has no cap and recovers faster.
