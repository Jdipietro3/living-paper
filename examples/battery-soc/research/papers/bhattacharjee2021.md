---
title: Estimating state of charge for xEV batteries using 1D convolutional neural networks and transfer learning
authors: [A. Bhattacharjee, A. Verma, S. Mishra, T. K. Saha]
year: 2021
link: https://doi.org/10.1109/TVT.2021.3064287
theme: Transfer between cells
usefulness: some
read: abstract
---
This paper trains a one-dimensional convolutional network on two public battery datasets, tests how it copes with noise, and then uses transfer learning to move it to a battery with a different chemistry. After transfer, the network learns well from much less data than it would otherwise need. Our literature review identifies the two datasets as the same LG and Panasonic cells we use, though the abstract doesn't name them. That makes it the nearest comparison for transfer between our two cells. It starts from real data where we start from simulation, so it shows that the transfer works and not that simulated cells are enough.
