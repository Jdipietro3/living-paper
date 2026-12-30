"""Save the example study as plain files, so the real page can run on a website with no server.

    python site/make_demo.py

Writes site/demo/. The page is page.html itself with its three server addresses swapped for files.
"""

import json
import re
import shutil
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
sys.path.insert(0, str(SITE.parent))
import serve  # noqa: E402

STUDY = SITE.parent / "examples" / "battery-soc"
DEMO = SITE / "demo"
REPLAYED, REPLAYED_FILE = "learning-curve", "results/learning_curve.csv"

# Stands in for the server. With ?replay, the project page says how many rows of one result file exist so far.
SOURCE = """<script>
const replay = new URLSearchParams(location.search).has("replay");
if (replay) {
  document.documentElement.classList.add("replaying");
  HTMLElement.prototype.focus = () => {};  // leave the keyboard with the page around it
}
let whole = null, rows = 14, sent = -1;
addEventListener("message", e => { if (replay && e.source === parent && Number.isInteger(e.data?.rows)) rows = e.data.rows; });
async function getPaper() {
  whole ??= await (await fetch("paper.json")).json();
  if (sent === (replay ? rows : 0)) return new Response(null, { status: 204 });
  sent = replay ? rows : 0;
  const paper = structuredClone(whole), run = paper.experiments.find(e => e.id === "REPLAYED");
  if (replay && rows < run.chart.points.length) {
    run.progress = { done: rows, of: run.chart.points.length };
    run.chart.points = run.chart.points.slice(0, rows);
    run.fields.status = "running"; run.text = ""; run.visuals = {};
  }
  return new Response(JSON.stringify(paper), { headers: { "X-Version": String(sent) } });
}
</script>
<style>@media (max-width: 30rem) { .replaying .sections, .replaying .strip-row > :not(:first-child) { display: none; } }</style>
""".replace("REPLAYED", REPLAYED)


def swap(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"page.html has changed. Expected this once, found it {text.count(old)} times: {old}")
    return text.replace(old, new)


def main():
    page = serve.PAGE.read_text(encoding="utf-8")
    page = swap(page, "/figure?path=${encodeURIComponent(path)}", "files/${path}")
    page = swap(page, "/visual?path=${encodeURIComponent(path)}&amp;v=${stamp}", "files/${path}?v=${stamp}")
    page = swap(page, "fetch(`/api/paper?seen=${version}`)", "getPaper()")
    page = swap(page, "setTimeout(refresh, 1500)", "if (replay) setTimeout(refresh, 150)")
    page = swap(page, 'if (localStorage.getItem("view")', 'if (!replay && localStorage.getItem("view")')
    page = swap(page, "<title>Living paper</title>", "<title>Living paper</title>\n" + SOURCE)

    paper = serve.load_paper(STUDY)
    entries = [e for name in serve.SECTIONS if (e := paper[name])] + [e for kind in serve.FOLDERS for e in paper[kind]]
    problems = [f'{e["id"]}: {p}' for e in entries for p in e["problems"]]
    if problems:
        raise SystemExit("The example has problems:\n" + "\n".join(problems))
    for entry in entries:  # file times mean nothing in a copy
        for part in [entry, entry.get("chart"), entry.get("progress")]:
            if part:
                part["modified"] = 0

    if DEMO.exists():
        shutil.rmtree(DEMO)
    figures = {p for e in entries for p in re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", e["text"]) if not p.endswith(".html")}
    for path in figures | {REPLAYED_FILE}:
        (DEMO / "files" / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(STUDY / path, DEMO / "files" / path)
    rules = f'<meta http-equiv="Content-Security-Policy" content="{serve.VISUAL_RULES.replace("sandbox allow-scripts; ", "")}">'
    for path in {p for e in entries for p in e["visuals"]}:
        (DEMO / "files" / path).parent.mkdir(parents=True, exist_ok=True)
        visual = serve.load_visual(STUDY, path).replace('<meta charset="utf-8">', '<meta charset="utf-8">' + rules, 1)
        (DEMO / "files" / path).write_text(visual, encoding="utf-8")
    (DEMO / "index.html").write_text(page, encoding="utf-8")
    (DEMO / "paper.json").write_text(json.dumps(paper), encoding="utf-8")
    print(f"Wrote {sum(p.is_file() for p in DEMO.rglob('*'))} files to {DEMO}")


if __name__ == "__main__":
    main()
