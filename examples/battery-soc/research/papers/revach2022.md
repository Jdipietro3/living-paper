---
title: "KalmanNet: neural network aided Kalman filtering for partially known dynamics"
authors: [G. Revach, N. Shlezinger, X. Ni, A. L. Escoriza, R. J. G. van Sloun, Y. C. Eldar]
year: 2022
link: https://doi.org/10.1109/TSP.2022.3158588
theme: Learned filters
usefulness: high
read: abstract
---
A Kalman filter combines a model's prediction with a measurement, and it works best when the model is accurate. KalmanNet keeps the filter's structure but puts a recurrent network inside it, so it can learn from data what the model gets wrong. In numerical tests it beats classic filters on nonlinear systems, both when their model is wrong and when it's right. It isn't a battery paper, but it's the precedent for the most important choice in our design. Our first version had no memory and confused lasting voltage errors with a wrong charge estimate, so we added a GRU for the same reason KalmanNet has one. We checked that choice ourselves in [[correction-variants]].
