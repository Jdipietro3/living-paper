---
title: Robust xEV battery state-of-charge estimator design using a feedforward deep neural network
authors: [C. Vidal, P. Kollmeyer, et al.]
year: 2020
link: https://doi.org/10.4271/2020-01-1181
theme: Published networks on our cells
usefulness: high
read: abstract
---
The authors design a feedforward network that estimates charge directly from voltage, current and temperature, with no battery model. During training they add errors to the sensor readings that are typical of the sensors in production cars, so the network learns to tolerate them. Trained on one NMC and one NCA cell, it reaches about 1% RMSE. We use it as the published network in our main comparison. A version of it ships with the LG HG2 data, so we could rebuild it closely and retrain it on exactly the files our model gets. In our harder test it scores 8.87% from one HG2 file and 2.07% from all 48.
