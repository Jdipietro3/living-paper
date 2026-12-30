---
name: research
description: Run a research project as a paper that stays up to date in research/, from question and literature review to data, method, results and discussion. Use when the user starts or continues a study, looks for prior work, digs into a dataset, plans or runs experiments, or wants conclusions drawn from results.
---

The study is written up as a paper while it happens, in `research/`. The user follows it on a live page, so what matters goes in the files and not only in the chat.

- **Question.** What we want to know, why it matters, and what would count as a yes or a no.
- **Literature.** Comes before the method is settled. Look for the closest work, the strongest baselines and evidence against the idea. Each paper gets one short annotated-bibliography paragraph, first what it's about and what it found, then why it's relevant here. Write it from the paper or its abstract.
- **Data.** Explore it before the method is settled, and show the user what you find, including what you'd normally notice or assume without saying. That covers what was recorded, what stands out and what it means for this study, and what we're taking for granted. Choose the checks and charts that suit the data. Compare the test set with the training data, look at the plots as well as the numbers, and test a finding before writing it down.
- **Method.** Every choice has a reason, from a paper, an experiment or a stated assumption. The metric and the comparison are set before seeing results.
- **Results.** An experiment's question and reason are written down before it runs. All methods are scored the same way. Results that didn't work out stay in, and each one says how sure we can be.
- **Discussion.** What the results mean, what else could explain them, and where they stop applying. Claims link to the experiment or paper behind them.

**Learn from the last study.** `~/living-paper/lessons.md`, in the user's home folder, lists the mistakes from past studies and how they were fixed. Read it before planning a new study and again before the first full run. Tell the user which lessons apply and what this study does about each, and put that in `method.md`. When a mistake comes to light, add it to that file straight away, in the way its last section describes, and tell the user. If the file doesn't exist yet, start it with the first lesson.

Moving back and forth is normal. When the data disagrees with the plan, change the plan and record why.

**Show it.** The page has simple charts built in. When something else would explain it better, such as a boxplot, a timeline or a diagram of the method, write it yourself in `research/visuals/`. Draw it from the result files, and look at it on the page.

Check in with the user after the literature, after the data, before expensive runs and before the discussion. When the study is finished, offer to make a project page with the `project-page` skill. Keep `now.md` current, and write for someone who has been away for a day.

The file format is in `${CLAUDE_SKILL_DIR}/files.md`. Read it before writing the first file. `python "${CLAUDE_PLUGIN_ROOT}/serve.py" <project folder>` serves the page at http://localhost:4173, and `--port` changes the port.
