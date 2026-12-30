---
name: Simulated ranges
question: Do the simulated cells cover how the real cell behaves?
why: Pretraining can't help if real cells sit outside what the simulator produces
status: done
date: 2026-12-17
source: results/02_simulate_pilot
---
Not on the first try. The real HG2 cell had lower resistance than 95% or more of the simulated ones. After shifting the ranges it sits between the 22nd and 70th percentile, well inside.

![Two scatter plots of simulated cells with real HG2 drives inside the cloud, for resistance against temperature and for heating against current.](research/figures/sim_vs_hg2.png)

An earlier batch was thrown away because its lower voltage limit was 2.5 V instead of 2.8 V.

Shifting the simulator toward the test cell could look like tuning to the answer. A later check centred the ranges on the unmodified cell and did as well or better on both cells, with one seed each.
