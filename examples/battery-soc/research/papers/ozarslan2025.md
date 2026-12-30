---
title: Transfer learning for state of charge estimation across batteries and chemistries
authors: [E. B. Özarslan, S. Kurşun]
year: 2025
link: https://doi.org/10.1007/s11581-025-06846-5
theme: Transfer between cells
usefulness: some
read: abstract
---
A small recurrent network with attention is trained on one set of batteries and then adapted to a new cell using a single labelled charge cycle. The adaptation has two steps, first updating only the output layers and then the whole network. On a pulse and rest test the error is about 0.8% of full scale. The low-data setting is close to ours, and we had already tested the two steps separately in [[head-only]]. Tuning only the GRU was better with one or two files, and tuning the whole model was better by eight, so doing them in sequence is worth trying. A pulse test is much gentler than real driving, so its error can't be set beside ours.
