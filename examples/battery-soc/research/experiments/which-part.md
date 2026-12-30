---
name: Which part does the work
question: Does the model need the transformer, the feedback, or a network at all?
why: The large model only makes sense if its parts are doing something
status: done
date: 2026-12-19
because_of: [first-curve]
chart:
  kind: bar
  file: results/which_part.csv
  title: Error when trained from scratch on 8 real files
  unit: SoC RMSE after 20 minutes, %
  x: model
  y: rmse
  panel: cell
source: results/05d_ablations
---
It needs a network, but not this large one. Trained from scratch, the GRU alone matches the full model, and a linear version is 5 to 6 points worse.

Taking the feedback away (so the model never sees its own last estimate) costs nothing here and gives the best Panasonic score in the project, 1.24% with all 33 files. It can't fix errors larger than its limit, though, so it may fail on very wrong starts. That hasn't been tested. These runs are exploratory.
