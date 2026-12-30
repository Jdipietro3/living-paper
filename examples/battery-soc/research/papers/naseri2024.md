---
title: Robust battery state-of-charge estimation in presence of model uncertainties using KalmanNet
authors: [F. Naseri, A. C. S. Jensen, E. Schaltz]
year: 2024
link: https://doi.org/10.1109/IECON55916.2024.10905256
theme: Learned filters
usefulness: some
read: abstract
---
This paper applies the KalmanNet idea from [[revach2022]] to battery charge. A recurrent network predicts how strongly the filter should trust each voltage reading, and it's trained and tested on driving cycles from a large pouch cell. When the battery model is off by 5%, it's about 0.5% more accurate than a standard Kalman filter, and it needs 20% less training data than similar learned methods. It shows that a learned filter works on real batteries, so our contribution can't be the filter itself. It doesn't use simulated data or test very small amounts of real data.
