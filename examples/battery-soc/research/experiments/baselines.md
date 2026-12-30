---
name: Existing methods
question: How well do the methods battery systems already use work on real drives?
why: We need to know what a learned model has to beat, and where it's weak
status: done
date: 2026-12-17
source: results/01_baselines_hg2
---
A Kalman filter is good in mild weather, at 1.6 to 2.2% error from 0 to 40 °C, and clearly worse in the cold. Counting current is excellent from a correct start and never recovers from a wrong one.

That sets the target. A learned model has to recover from wrong starts and hold up in the cold.
