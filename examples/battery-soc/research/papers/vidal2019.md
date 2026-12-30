---
title: Li-ion battery state of charge estimation using LSTM with transfer learning
authors: [C. Vidal, P. Kollmeyer, E. Chemali, A. Emadi]
year: 2019
link: https://doi.org/10.1109/ITEC.2019.8790543
theme: Transfer between cells
usefulness: some
read: abstract
---
Kalman filters need careful testing and tuning for every battery type. This paper trains a recurrent network on one dataset and uses its weights as the starting point for another, to avoid repeating that work. It reports up to 64% better accuracy, or similar accuracy from less training data. It's early evidence for the effect we measure, and it comes from the group that published both of our datasets. The abstract doesn't say what the source data was. One of our search reports claimed it was synthetic, which would make it direct prior work, so that needs checking in the full text.
