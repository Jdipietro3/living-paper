---
title: Deep learning approach towards accurate state of charge estimation using a self-supervised transformer
authors: [M. A. Hannan, et al.]
year: 2021
link: https://doi.org/10.1038/s41598-021-98915-8
theme: Transfer between cells
usefulness: some
read: abstract
---
The authors train a transformer in two stages. It first learns from battery data without charge labels, then learns to estimate charge. It reaches 0.90% RMSE at constant temperature and stays under 1.9% with only 20% of the training data. The pretrained weights also transfer to a cell with a different chemistry. It supports the general idea behind our work, that pretraining a transformer cuts the labelled data it needs. The budget is very different, though. A fifth of a full dataset is still far more than the 1 to 8 drives we allow.
