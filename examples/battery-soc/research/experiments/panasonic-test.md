---
name: Panasonic test
question: Does the result repeat on a second cell, using rules written in advance?
why: The HG2 test set had been looked at many times, so it could no longer confirm anything
status: done
date: 2026-12-19
because_of: [first-curve]
source: [panasonic-preregistration.md, results/14_panasonic_summary]
---
Only partly. Pretraining looked better in every comparison, but two of the three criteria failed because the intervals reached zero.

| Criterion | Result |
|---|---|
| Beats from scratch at 1 and 2 files | Failed |
| Beats the published network at 1, 2, 4 and 8 files | Failed |
| Within 0.5 points of the Kalman filter at 8 files | Passed |

This was judged with the first pretrained model, which turned out to be the worst of three seeds. Averaged over the three, the first criterion passes. That average was promised before scoring, but it's a secondary result and doesn't change the verdict.
