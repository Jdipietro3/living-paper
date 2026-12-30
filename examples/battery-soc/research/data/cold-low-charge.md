---
name: No cold driving at low charge
title: There is no driving below 40% charge at −20 °C
status: limits
source: [data/hg2, data/panasonic]
chart:
  file: results/data_hours.csv
  kind: grid
  title: Hours of driving, by temperature and charge
  unit: Hours. Columns are charge in percent, and outlined cells have no data
  x: charge
  y: temperature
  value: hours
  panel: cell
---
At −20 °C the HG2 drives stop at 43% charge and the Panasonic drives at 42%. In the cold, the HG2 cell reaches its 2.8 V limit sooner, and the Panasonic tests were planned to stop there.

### Why it matters here

A driver cares most about the estimate when the car is cold and nearly empty, and neither cell has a single hour of that. The scores say nothing about it.

### What we're doing

The discussion says the results stop at about 40% charge at −20 °C. Nobody can fix this without new recordings.
