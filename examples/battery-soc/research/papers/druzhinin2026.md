---
title: What limits lithium-ion battery state of charge estimation with a hybrid large language model?
authors: [A. A. Druzhinin]
year: 2026
link: https://doi.org/10.3390/batteries12100427
theme: Model size
usefulness: high
read: abstract
---
This paper adapts a frozen 4-billion-parameter language model to estimate battery charge and asks what limits its accuracy. It reaches 1.17% mean error on a pool of drive cycles, but a small recurrent network with 0.2 million parameters gets 1.18% on the same split. In a diagnostic test, 98.4% of the remaining error was a constant offset within each window, meaning the model tracks changes well and mostly gets the starting charge wrong. Both findings matter here. The first agrees with [[which-part]], where our small GRU matches the large model when trained from scratch. The second suggests a test we haven't run, which is to check whether our own errors are also mostly a wrong start.
