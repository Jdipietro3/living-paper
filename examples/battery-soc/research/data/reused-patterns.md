---
name: Test drives reuse training patterns
title: Almost none of the driving in the test drives is new
status: limits
source: [data/hg2, data/panasonic]
chart:
  file: results/data_patterns.csv
  title: Ten minutes from two test drives, over matching training drives
  unit: Current in amps, where positive drains the cell. LG HG2
  x: minute
  y: amps
  group: drive
  panel: pair
  series: {train: Training drive, test: Test drive}
  x_label: Minutes
---
The lab ran the same driving patterns at every temperature, and built its mixed drives by shuffling pieces of the standard ones. So each test drive is made of driving that's also in the training pool, recorded warmer or colder. We compared them a minute at a time and found at least 89% of every test pattern in the pool.

The US06 drives were held back at every temperature, but all eight mixed drives contain long stretches of the same pattern.

![What the eight mixed drives are made of](research/visuals/mixed-drives.html)

### Why it matters here

A model could do well by recognising driving it was tuned on, and this test can't rule that out. With 4 or 8 tuning files, at least 87% of every test drive was already covered, so there are no unfamiliar drives to compare against. Learned models tuned on the same files all had this advantage. A Kalman filter gains much less from it, so be most careful with the lead over the filter.

### What we're doing

The discussion says that the test covers a new temperature but not new driving. Scoring drives from another source would settle it.
