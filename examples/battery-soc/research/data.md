---
chart:
  file: results/data_drives.csv
  kind: grid
  title: Every drive in the study, by temperature
  unit: One square is one driving pattern at one temperature. M1 to M8 are mixed drives and C1 to C4 are combined cycles
  x: pattern
  y: temperature
  value: use
  panel: cell
  series: {train: Training pool, test: Test, left: "Recorded, left out"}
  outline: left
  empty: Not recorded
---
The study uses 110 recorded drives from two battery cells, about 227 hours in all. Three findings limit what the results can say, and four of the seven assumptions behind the data haven't been checked.

| | LG HG2 | Panasonic |
|---|---|---|
| Drives used | 64 | 46 |
| Hours | 123 | 104 |
| Training pool | 48 drives | 33 drives |
| Test | 16 drives | 13 drives |
| Temperature | −20 to 40 °C | −20 to 25 °C |
| Voltage | 2.80 to 4.20 V | 2.49 to 4.21 V |

Each drive has voltage, current and temperature once a second. No readings are missing from the prepared files. The Panasonic HWFET drive at 25 °C was run twice, so its square below stands for two drives.
