Pretraining on simulated cells works for the problem it was meant to solve, which is having very little real data. Whether that beats what a battery system runs today depends on how many real drives you have.

## Is it worth it?

| Real files you have | Best choice | Why |
|---|---|---|
| 1 | Small pretrained model (19k) | Lowest error on both cells, though its Panasonic lead is within the noise |
| 2 to 4 | Kalman filter | Same error, and about a thousandth of the arithmetic of the large model |
| 8 | Large pretrained model (835k) | 1.27% against 2.00% on HG2, and 1.95% against 3.88% on Panasonic |
| Nearly all of them | Pretraining matters little | It gains 0.26 points on HG2 and nothing on Panasonic |

The large model needs about 1,000 times the filter's arithmetic. That's still a small load for a car's microcontroller. Its 3.3 MB of weights is the harder part. The small model takes 76 kB. See [[cost]].

## What the results support

**Simulation replaces some real data.** Matching the pretrained model takes 2.4 to 5.2 times as many real files from scratch ([[learning-curve]]). It holds on two cells and three pretraining seeds.

**Pretraining is what the large model is good for.** Trained from scratch on 8 files, a GRU alone does as well as the full model ([[which-part]]). A similar result was published by [[druzhinin2026]].

**About 2,000 simulated cells is enough.** Beyond that, accuracy after fine-tuning stops improving ([[more-cells]]).

**The baseline changes the story.** Against a weak Kalman filter this would read as "learning beats physics". Against a tuned one it's a tie with little data and a modest win with more.

## Limitations

- Two cells, both nickel-rich. There's no LFP cell, where voltage says much less about charge, and no ageing study.
- The test drives cover a new temperature but almost no new driving ([[reused-patterns]]), so they can't show how the models handle an unfamiliar trip.
- At −20 °C the results stop at about 40% charge ([[cold-low-charge]]).
- The Panasonic test failed two of its three written criteria with the first pretrained model ([[panasonic-test]]). Later Panasonic results are after the fact.
- The HG2 test set was looked at many times during development, so its results are exploratory.
- It still needs a slow C/20 discharge test of each cell, the same one the Kalman filter needs.
- From a correct start, it doesn't beat plain current counting over an hour.
- The Kalman filters have no hysteresis state, which [[tran2021]] found helps cells like the Panasonic one. That filter may be handicapped.

## Open questions

- Why does the 19k model beat the 835k model at one file?
- Does the large model survive being stored in 8-bit weights?
- What happens with starts more than 20 points wrong, or drives longer than a day?
