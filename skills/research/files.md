# The files in research/

```
research/
  now.md               what's running and what comes next
  question.md
  literature.md        the short synthesis
  papers/<key>.md      one per paper
  data.md              what was recorded
  data/<id>.md         one per thing that stands out in the data
  assumptions.md       what the study takes for granted about its data
  method.md
  experiments/<id>.md  one per experiment, written before it runs
  discussion.md
  visuals/<name>.html  custom plots and diagrams
```

Every file is Markdown. `[[gru-seeds]]` or `[[revach2022]]` links to an experiment, paper or finding by its file name, so names can't repeat, and images use a path from the project folder. The page is dark and shows images as they are, so a figure drawn on a dark background (`#151716`) fits best. `now.md` can start with a `next:` field, which fills the top bar.

The first paragraph of an experiment or finding sits above its chart and the rest goes below, folded under "Details" in the stream, so put the finding first. A paper's entry is always shown whole.

## A paper

```
---
title: "KalmanNet: neural network aided Kalman filtering"
authors: [G. Revach, N. Shlezinger]
year: 2022
link: https://doi.org/10.1109/TSP.2022.3158588
theme: Learned filters
usefulness: high        # high, some, background or none
read: abstract          # full, part, abstract or record (record means only that it exists)
---
A Kalman filter combines a model's prediction with a measurement, and it works best when
the model is accurate. KalmanNet keeps the filter's structure but puts a recurrent network
inside it, so it can learn from data what the model gets wrong. [...] It isn't a battery
paper, but it's the precedent for the most important choice in our design. [...]
```

Write it like an entry in an annotated bibliography, as one short paragraph of about 100 words. First say what the paper is about, what it did and what it found, so that someone who has only seen the title can follow. Then say why it's relevant to this project. That can include what it changed, or why its numbers can't be compared with ours. Take the summary from the paper or its abstract and not from a search result.

`title`, `usefulness`, `read` and the paragraph are required. The page says so when one is missing.

## The data

`data.md` opens the section with what was recorded, how much of it, and how it's split. A small table works well, and it can have a `chart:`. Each thing that stands out gets its own file in `data/`.

```
---
name: No cold driving at low charge
title: There is no driving below 40% charge at −20 °C
status: limits          # limits, open, clear or handled
source: scripts/check_data.py    # optional
chart: {file: results/hours.csv, kind: grid, x: charge, y: temperature, value: hours, panel: cell, unit: hours}
---
What we found, in a sentence or two.

### Why it matters here

### What we're doing
```

`title`, `status` and the text are required. `limits` means it narrows what the results can say, `open` that it's still being checked, `clear` that it was checked and makes no difference, and `handled` that something was done about it.

`assumptions.md` is a table with the unchecked ones first. The second column is `Not checked`, `Partly checked`, `Holds` or `Doesn't hold`.

```
| Assumption | Status | How we know |
|---|---|---|
| The sensor clock never drifts | Not checked | Comparing it with the GPS time would check it |
```

## An experiment

```
---
name: Final learning curve
question: How much real data does pretraining save?
why: This is the main question of the study
status: running         # planned, running, done or superseded
date: 2026-12-20
because_of: [more-cells, lyu2026]
progress: {count: "results/finetune/*/done.json", of: 40}
chart:
  file: results/curve.csv
  title: Error by number of real files
  unit: RMSE, %
  x: n_files
  y: mean
  low: ci_low           # optional interval
  high: ci_high
  group: method         # optional, one line each
  series: {pretrained: Pretrained, scratch: From scratch}   # optional, picks and names the lines
  panel: cell           # optional, one small chart each
  x_label: Real files
  scale: log            # optional
---
What the result shows, in a sentence or two.
```

`question`, `why` and `status` are required, and a finished experiment needs its result written down. `progress` can count rows instead, with `{rows: results/curve.csv, of: 40}`. A replaced experiment gets `status: superseded` and `superseded_by: <id>`.

## Charts

An experiment, a finding or `data.md` can have one chart. Without a `kind` it's a line chart, and with more than 40 numbers along the bottom it becomes a plain trace, which suits recordings and training curves. `kind: bar` is for categories.

`kind: grid` has labels on both sides and a `value` column. Numbers make a heatmap. Words make coloured squares, which `series` can name, as in `{train: Training, test: Test}`. `outline: dropped` draws one of the words as an empty outline, and `empty: Not recorded` names the cells that have no row. Rows and columns keep the order of the CSV.

Charts read CSVs up to 1 MB, so point them at a summary file and not at raw predictions. A last row that's still being written is left out until it's complete.

## Your own visuals

Anything the charts can't show can be a small web page of your own, such as a boxplot, a scatter plot, a timeline or a diagram. Put it in `research/visuals/` and add it to any file like an image, on its own line. Right after an entry's first paragraph, it sits under the chart and stays in view in the stream.

```
![Error on every test drive](research/visuals/drive-errors.html)
```

```
<meta name="data" content="results/drive_errors.csv">
<div id="plot"></div>
<script>
const rows = data["results/drive_errors.csv"];   // a list of rows, with numbers as numbers
</script>
```

Each `meta` line names a CSV from the project folder, and the visual redraws when that file changes. Plot the values from there and don't type them into the page, so that the picture can't drift from the results.

- The page adds the title and the dark theme. Use its colours, which are `--paper`, `--ink`, `--text`, `--graphite`, `--grid`, `--axis` and `--s1` to `--s8` for series.
- It runs in a sandbox with no network, so everything has to be in the one file and chart libraries can't be loaded from the web.
- The height follows the content, so don't size anything with `vh`. The width can be anything from a phone to about 770 pixels. Redraw on `resize`.
- An error in the script shows up in red where the visual should be.
