Can a battery state-of-charge estimator learn mostly from simulated cells, so that it needs only a few real drives from the cell it will run on? And is it then worth using over the Kalman filter that battery systems already run?

State of charge (SoC) is how full the cell is. It can't be measured directly while driving. Counting current works from a known start but never recovers from a wrong one, and learned estimators usually need most of a dataset to do well.

## What would answer it

These rules were written before the first experiment.

| Outcome | What we'd see | What we'd do |
|---|---|---|
| Go | Pretrained on 2 real files does at least as well as from scratch on 8, and beats the Kalman filter | Build adapters for other chemistries |
| Try again | It wins on simulated cells but the gap to real cells is large | Improve the simulator |
| Stop | The pretrained and from-scratch curves overlap | Drop pretraining |

## Where it came out

Between "go" and "try again". On two files the pretrained model scores 2.54% on LG HG2 against 1.90% from scratch on eight, so the first rule wasn't met there. On Panasonic it's close, 3.66% against 3.40%. Pretraining clearly helps at every small budget, but the win over the Kalman filter is only clear in two places, at 8 files for the large model and at one HG2 file for the small one. The [discussion](#/discussion) covers whether that's enough.
