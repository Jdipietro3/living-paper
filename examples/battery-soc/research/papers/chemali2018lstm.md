---
title: Long short-term memory networks for accurate state-of-charge estimation of Li-ion batteries
authors: [E. Chemali, P. J. Kollmeyer, M. Preindl, R. Ahmed, A. Emadi]
year: 2018
link: https://doi.org/10.1109/TIE.2017.2787586
theme: Published networks on our cells
usefulness: background
read: abstract
---
One of the first papers to estimate battery charge with a recurrent network and nothing else, without a battery model or a filter. A single network handles several temperatures and reaches 0.573% mean error at a fixed temperature, or 1.606% while the temperature rises from 10 to 25 °C. The 0.573% figure is often quoted for the Panasonic cell, so a reader may ask why our errors are higher. According to our review, it trains on most of the dataset and doesn't test wrong starts or sensor errors. That makes it a much easier test than ours, and it's here to explain the gap.
