---
name: Compute cost
question: What does the extra accuracy cost to run?
why: A battery system has a small processor, so a win that doesn't fit isn't useful
status: done
date: 2026-12-21
because_of: [learning-curve]
source: results/16_speed_test
---
The large model needs about 1,000 times the arithmetic of a Kalman filter, and the small one about 21 times. Arithmetic isn't the obstacle for either. The large model's 3.3 MB of weights is.

| Method | Parameters | Multiply-adds per second | Weights |
|---|---|---|---|
| Kalman filter, one branch | 7 | 88 | under 1 kB |
| Published network (FNN) | 3.5k | 3,400 | 14 kB |
| Small model | 19k | 1,900 | 76 kB |
| Large model | 835k | 88,600 | 3.3 MB |

Stored in 8-bit weights the large model would be 0.8 MB. Its accuracy at 8 bits hasn't been checked.
