---
name: project-page
description: Build the project page for a finished research project, a short website that explains the paper and can be published on GitHub Pages. Use when the user has a study, paper, report or set of results and wants a project page, paper website or github.io page, or wants to revise or publish one.
---

# Project page

A project page is the version of a paper that someone reads in three minutes. It should be easier to follow than the paper, and it should send people who want more to the PDF and the code.

Notes on a dozen good ones are in [references/example-pages.md](references/example-pages.md). Read them for ideas about how research can be explained, then set them aside and work out what this project needs. They aren't layouts to pick from, and nothing here is a template. If the finished page could hold a different project with the words swapped, it isn't finished.

## Start with the project

If the study was run with this plugin, its question, papers, data, method, results and discussion are in `research/`, and `research/visuals/` may already have a drawing worth reusing. Otherwise read the paper or report in full. Either way, look at the results files, the figure code and the README too. Before building, be able to answer these:

- What is the one thing a visitor should remember?
- What has to be understood before the results mean anything? This is usually what the method takes in and puts out, and how it was trained or tested.
- What is the strongest visual the project already has, or could have? It might be a video, a diagram, one worked example, a chart or a gallery of failures.
- Which results went against the project?
- Which terms does the project use, and which of them could be mistaken for each other?

If the main claim isn't written down anywhere, ask the user for it.

## Let the project shape the page

Work out the order and form from the answers above. What would a smart person outside the field need to see first, and what would they ask next? The page can follow those questions. A project with one surprising result, a project comparing five methods and a project about a new dataset should end up looking quite different from each other.

Invent a visual if the project calls for one that none of the examples have. Think about what makes this project's idea click when someone explains it out loud, and try to draw that.

Tell the user in a few sentences how you plan to explain the project and why, then carry on. If two very different ideas both seem strong, describe both and let them choose.

Whatever the form, visitors should be able to find who made it and when, the paper, the code, how to cite it, its limitations, and credits and licences for any data. Mention how AI tools were used if the paper does. Keep the text short unless the explanation is the point.

## What has gone wrong on past pages

- **Explain what it is before showing how well it does.** One page opened with a live demo and left the method for later, and it was more confusing than the paper. The version that worked opened with a diagram of the model, then one of how it was trained and tested.
- **Interactivity has to explain something.** A simulator with several sliders was cut, and a few side-by-side charts with a switch between examples did the job better. Ask of any control whether a still picture would teach the same thing.
- **Use the paper's words, every time.** Define the terms that could be confused once, near the top, then keep using them in the text, charts, legends and tables. Don't shorten a term in a way that hides a step, such as calling a model "pretrained" when it was also fine-tuned.
- **Label both axes on every plot**, with units, including small illustrative ones.
- **Mark the best score in each column** of a results table, and say in a note if the best average isn't a clear win.
- **Use plain section names.** "Conclusion" and "Limitations" beat "Which one to use" and "What it doesn't show".
- **Leave out how long something took to run**, unless speed is a result.
- **Make the Paper button open the PDF itself**, hosted next to the page, not GitHub's file viewer.

## Keep it honest

The page makes the same claims as the paper, at the same strength. Shortening is where overclaiming gets in, so check each shortened sentence against the original. Show ties and losses as well as wins, include an example where the method loses if there is one, and say how examples were picked. Say "tie" where the interval includes zero.

Generate the page's data from the project's own results files with a small script kept in the repo, so it can be rerun when the results change. Don't retype numbers into chart code.

When a number on the page disagrees with the paper, work out which is right before going on. Rebuilding results for a page has turned up mistakes in the paper before. Tell the user about those, and don't change the paper without asking.

## Building it

Plain HTML, CSS and JavaScript in a `site/` folder is enough for nearly every page, with no build step. Use a framework only if the project already has one or the user asks.

- Draw charts and diagrams as SVG in the page. Paper figures are sized for print and are hard to read on a phone. Keep the paper's colours for each method.
- Diagrams with several labelled boxes usually need a second, narrower layout for phones.
- Give the design its own character, suited to the subject. The usual centred academic layout says nothing about the project. Use whichever design and writing skills are available, and follow the user's writing style.
- If the page has a light and a dark version, don't describe a line by a colour that changes between them.
- Compress images and video, and host large video elsewhere. Check that fonts are licensed for reuse.
- Add a page title, a description, link-preview tags and a favicon made for the project.

One finished page is at https://jdipietro3.github.io/pretrained-soc-observer/, with its code in the `site/` folder of https://github.com/Jdipietro3/pretrained-soc-observer. It's useful for technique, such as charts drawn from a generated data file and a diagram with two layouts. Its structure and look were made for that project, so don't reuse them.

## Check it before showing it

- Serve the folder locally and open it in a browser. Opening the file directly can stop scripts from loading.
- Look at it at desktop and phone width. Check for sideways scrolling, overlapping labels and console errors.
- Try every control and link.
- Compare every number on the page with the paper or results files, by script where possible.
- Reread it as someone who hasn't seen the paper. By the first results chart, would they know what's being compared and what the score means?
- Search the page and its data files for local paths, emails and anything else private.

Browsers hold on to old data files, so reload without the cache after a change. Then show the user the page and what you'd like them to look at. Expect a round or two of changes.

## Publishing

Publishing is public, so wait for the user's go-ahead. On a free GitHub account the repo has to be public too, which shows everything in it and its history, `research/` included. If it's private now, say so and ask about that separately. Once they've agreed:

1. Copy [assets/pages.yml](assets/pages.yml) to `.github/workflows/pages.yml` and fix the paths and branch. It publishes `site/` on each push and copies the PDF in, so the repo keeps a single copy of the paper. Check that the action versions in it are still current.
2. Before pushing, turn Pages on for the repo, set to deploy from a workflow, or the first run will fail: `gh api -X POST repos/OWNER/REPO/pages -f build_type=workflow`.
3. Link the page from the README and set it as the repo's website.
4. After the run finishes, open the live address. Check that the page loads without errors and the hosted PDF matches the local one.

The address will be `https://OWNER.github.io/REPO/`. Tell the user that later pushes to `site/` or the PDF update it automatically.
