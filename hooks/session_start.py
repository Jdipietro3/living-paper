"""Give a new, resumed or compacted session a short view of the study in research/.

Prints nothing in a project without that folder.
"""

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import serve  # noqa: E402

LONGEST = 1500  # characters of now.md or the question
MOST = 10  # papers or experiments listed by name
MOST_DATA = 5  # findings about the data, and unchecked assumptions


def shorten(text):
    return text if len(text) <= LONGEST else text[:LONGEST].rsplit(" ", 1)[0] + " [...]"


def listed(entries, line, folder, most=MOST):
    lines = [f"- {line(e)}" for e in entries[:most]]
    if len(entries) > most:
        lines.append(f"- and {len(entries) - most} more in {folder}")
    return "\n".join(lines)


def paper_line(entry):
    f = entry["fields"]
    return f"{entry['id']}: {f.get('title', 'no title')} ({f.get('usefulness', 'not rated')})"


def finding_line(entry):
    f = entry["fields"]
    return f"{entry['id']}: {f.get('title', 'no title')} ({f.get('status', 'no status')})"


def experiment_line(entry):
    f, progress = entry["fields"], entry.get("progress")
    status = str(f.get("status", "no status"))
    if progress and (status == "running" or progress["done"] < progress["of"]):
        status += f", {progress['done']} of {progress['of']} done"
    return f"{entry['id']}: {f.get('question', 'no question')} ({status})"


def guide():
    """The text of the research skill, so the prompt is written in one place."""
    skill = ROOT / "skills" / "research"
    text = serve.read_entry(skill / "SKILL.md")["text"]
    return text.replace("${CLAUDE_SKILL_DIR}", skill.as_posix()).replace("${CLAUDE_PLUGIN_ROOT}", ROOT.as_posix())


def summary(project):
    paper = serve.load_paper(project)
    if not paper["exists"]:
        return ""
    parts = ["This project has a study in `research/`. Its status, loaded by the living-paper plugin:"]
    if paper["now"]:
        upcoming = paper["now"]["fields"].get("next")
        parts.append("## Where it stands\n\n" + shorten(paper["now"]["text"]) + (f"\n\nNext: {upcoming}" if upcoming else ""))
    if paper["question"]:
        # Up to the first heading is the question itself
        parts.append("## Question\n\n" + shorten(re.split(r"(?m)^#{1,4} ", paper["question"]["text"])[0].strip()))
    rank = serve.ALLOWED["papers"]["usefulness"]
    papers = sorted(paper["papers"], key=lambda e: rank.index(e["fields"].get("usefulness")) if e["fields"].get("usefulness") in rank else 9)
    if papers:
        parts.append("## Papers, by usefulness\n\n" + listed(papers, paper_line, "research/papers"))
    order = serve.ALLOWED["findings"]["status"]
    findings = sorted(paper["findings"], key=lambda e: order.index(e["fields"].get("status")) if e["fields"].get("status") in order else 9)
    if findings:
        parts.append("## What stands out in the data\n\n" + listed(findings, finding_line, "research/data", MOST_DATA))
    unchecked = [r for r in (paper["assumptions"] or {}).get("rows", []) if r[1] != "Holds"]
    if unchecked:
        parts.append("## Assumptions about the data that aren't settled\n\n"
                     + listed(unchecked, lambda r: f"{r[0]} ({r[1].lower()})", "research/assumptions.md", MOST_DATA))
    experiments = sorted(paper["experiments"], key=lambda e: str(e["fields"].get("date", "")), reverse=True)
    experiments.sort(key=lambda e: e["fields"].get("status") != "running")
    if experiments:
        parts.append("## Experiments, newest first\n\n" + listed(experiments, experiment_line, "research/experiments"))
    parts.append("## How this study is run\n\n" + guide())
    return "\n\n".join(parts)


if __name__ == "__main__":
    text = summary(Path(os.environ.get("CLAUDE_PROJECT_DIR") or "."))
    if text:
        # JSON keeps accents and symbols safe on Windows, where printed text isn't UTF-8
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))
