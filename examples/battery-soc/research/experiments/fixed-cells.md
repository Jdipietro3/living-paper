---
name: One cell or many
question: Does it matter that the simulated cells are all different?
why: If one simulated cell works as well, the randomizing is wasted effort
status: done
date: 2026-12-18
because_of: [first-curve]
source: results/08_fixed_ablation
---
It matters before fine-tuning. With no real data, a model trained on identical cells scored 7.5% and one trained on varied cells 4.0%. After fine-tuning the difference was too small to call.
