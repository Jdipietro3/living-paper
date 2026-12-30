# Living paper

A Claude Code plugin that writes up a research project as a paper while the work is happening. You ask for things in the chat, and a page beside it fills in with the literature, the data, the method and each result.

[![The page, showing one experiment from a battery study](site/screenshot.png)](https://jdipietro3.github.io/living-paper/demo/#/results/learning-curve)

**[Project page](https://jdipietro3.github.io/living-paper/)** and an **[example study you can click through](https://jdipietro3.github.io/living-paper/demo/#/results/learning-curve)**

## Why

Claude can do a lot of a research project, but it tends to jump to conclusions or make assumptions without saying so. In a long session it's also hard to see the whole study, because early work scrolls away or drops out of Claude's memory.

This plugin handles those two problems with a short guide for Claude and a page for you. The guide sets out the sections of a paper and a few standards of evidence, and leaves the rest to Claude. The page shows what's been read, found, assumed and measured so far.

It isn't an automatic search for a better score. You pick the question, and Claude checks in with you along the way.

## Install

You need [Claude Code](https://claude.com/claude-code), in the desktop app or the terminal, and Python 3.9 or later that runs as `python`. There are no packages to install.

In the desktop app, you can paste this into a chat:

> Install the living-paper plugin from github.com/Jdipietro3/living-paper

Or run these in a terminal:

```
claude plugin marketplace add Jdipietro3/living-paper
claude plugin install living-paper@research-interface
```

Start a new session afterwards, in any project. Then ask a research question, or type `/living-paper:research`.

## Using it

Claude writes the study as Markdown files in a `research/` folder in your project, and your scripts save results as CSV files like they normally would. The page reads both and redraws when they change. Ask Claude to open it in the app's Browser pane, or start it yourself from a copy of this repo:

```
python serve.py path/to/your/project
```

Then open http://localhost:4173. If another study is using that port, add `--port 4174`. To look at a finished study, run `python serve.py examples/battery-soc`.

| Section | What's in it |
|---|---|
| Where it stands | What's running, what's next and what to know before trusting the numbers |
| Question | What we want to know, and what would count as a yes or a no |
| Literature | A short paragraph on each paper, saying what it found and why it's relevant, and how much of it Claude read |
| Data | What was recorded, what stands out in it, and every assumption with how it was checked |
| Method | The current design, with a reason for each choice |
| Results | One entry per experiment, including the ones that didn't work out. Charts fill in while it runs |
| Discussion | What the results mean, with a link to the evidence for each claim, and the limitations |

Literature, Data and Results can be read as a list with one entry open beside it, or as one long page.

Lines, bars, heatmaps and grids are built in. When something else would explain a result better, such as a boxplot or a diagram, Claude writes its own in `research/visuals/`. Those run in a sandbox that can't use the network, read your other files or change the page.

When a study is finished, ask for a project page, or type `/living-paper:project-page`. Claude turns the study into a short website and can publish it on GitHub Pages once you agree. The page for the [battery study](https://jdipietro3.github.io/pretrained-soc-observer/) is an example.

## What's in the plugin

| File | What it does |
|---|---|
| [`skills/research/SKILL.md`](skills/research/SKILL.md) | The guide for a study. Edit it to change how studies are run |
| [`skills/research/files.md`](skills/research/files.md) | The format of the files in `research/` |
| [`skills/project-page/`](skills/project-page/SKILL.md) | The guide for making a project page, with notes on a dozen good ones and a publishing workflow |
| [`hooks/session_start.py`](hooks/session_start.py) | Loads the study's status when a session starts, so Claude knows where things stand. It does nothing in projects without a `research/` folder |
| [`serve.py`](serve.py), [`page.html`](page.html) | The page. It only reads files and is only reachable from your own computer |

Claude also keeps `~/living-paper/lessons.md` in your user folder. It lists mistakes from past studies and how they were fixed, and Claude reads it before planning a new one.

## Limitations

- The guide is a prompt, so Claude can still skip a step. The page points out some gaps, such as an experiment with no reason given, but it can't judge the reasoning.
- The example study was finished before the plugin existed. Its files were written afterwards from the real records, so it shows the format and doesn't prove the plugin leads to better research.
- It has only been tested on Windows.
- Charts read CSV files of up to 1 MB, so a large results file needs a summary beside it.

## Working on it

```
python -m unittest discover tests
```

The project page is in `site/`. `python site/make_demo.py` rebuilds its demo from the example study, and GitHub does the same on every push.

## Credits

Made by Joseph DiPietro with Claude Code, and shared under the [MIT License](LICENSE).

The example comes from [Pretrained SoC observer](https://github.com/Jdipietro3/pretrained-soc-observer). Its measurements are from the [LG 18650HG2](https://doi.org/10.17632/cp3473x7xv.3) and [Panasonic 18650PF](https://doi.org/10.17632/wykht8y7tg.1) datasets by P. Kollmeyer and colleagues, shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
