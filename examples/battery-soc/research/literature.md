Training on simulated cells and then moving to real ones has been done before, and so has a learned correction inside a filter. That narrowed what we can claim. What we didn't find is anyone measuring how much real data simulation saves on the two public benchmark cells, with wrong starts, sensor errors and a properly tuned Kalman filter in the same test.

## What the papers changed

- **The claim.** [[azkue2022]] and [[chianese2025]] already pretrain on simulated cells, so ours is about data saved under a strict test, and not about simulation as an idea.
- **The correction.** [[revach2022]] uses a recurrent network to learn a filter's gain. That's why the correction got a GRU.
- **The baseline.** Our review reported that a one-branch circuit is too weak in the cold, citing [[lyu2026]], so we added a two-branch Kalman filter. It became the best filter on Panasonic. The abstract doesn't confirm that comparison, and [[tran2021]] found one branch best for cells like the HG2, which is also what we saw.
- **The small model.** [[druzhinin2026]] found a small GRU ties a 4-billion-parameter model, which matches what we see from scratch.

## Why published errors look better than ours

Errors of 0.5 to 2% on these cells mostly come from models that train on most of the dataset, start from the correct charge and see clean sensor data. We train on 1 to 8 files, start up to 20 points wrong and add sensor errors, so the numbers can't be set side by side.

## How it was checked

All 141 paper identifiers were looked up on December 19. Two didn't exist and those papers were dropped, and two pointed at the wrong paper. The paper entries were written from the abstracts on December 25. Nobody has read the full papers yet, so read the ones we rely on before citing them.

## Not covered

Whether a transformer feeding a recurrent network is a common design. The review only looked at battery papers and learned filters, so the reason for ours is our own test in [[correction-variants]].
