---
name: Kalman filter in the cold
question: Why does the Kalman filter get worse when it's given more files?
why: Error rising from 4 to 8 files looks like a bug, and it's the point where our model takes the lead
status: done
date: 2026-12-20
because_of: [learning-curve]
source: [results/17_ekf_diagnosis, results/17b_ekf_residuals]
---
It isn't a bug we could find. About two thirds of the loss comes from two cold, aggressive drives. With 8 files the filter always gets a circuit fitted on gentler cold drives, and that circuit underestimates how far voltage sags under hard use.

On Panasonic most of it comes from a single random pick whose circuit is off by 0.22 V. Where that offset comes from is still unknown. [[lyu2026]] describes a filter built for this kind of lasting mismatch. Leaving those cold files out, the large model still leads at 8 files, by 0.5 points on HG2 and 1.1 on Panasonic.
