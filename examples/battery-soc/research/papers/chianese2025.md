---
title: Real-time estimation of battery SoC through neural networks trained with model-based datasets
authors: [G. Chianese, L. Iannucci, O. Veneri, C. Capasso]
year: 2025
link: https://doi.org/10.1016/j.apenergy.2025.125783
theme: Learning from simulation
usefulness: high
read: abstract
---
The authors calibrate a physics-based model of one automotive lithium-ion cell with a small number of experiments, then use it to generate all the training data for their charge-estimating networks. Tested on real measurements across a range of temperatures and loads, those networks were about as accurate as ones trained on experimental data, and they ran on a microcontroller. This is the strongest published evidence that simulated training data can stand in for real data. It also limits our claim alongside [[azkue2022]]. The difference is that their simulator is fitted to the cell they test on, while ours covers 2,000 varied cells and relies on a few real drives to close the gap.
