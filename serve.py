"""Show a project's research/ folder as a paper that updates while the work happens.

    python serve.py path/to/project

Reads files and never writes them. Standard library only.
"""

import argparse
import csv
import hashlib
import io
import json
import os
import re
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

PAGE = Path(__file__).with_name("page.html")
SECTIONS = ["question", "literature", "data", "assumptions", "method", "discussion", "now"]
FOLDERS = {"papers": "papers", "findings": "data", "experiments": "experiments"}
NEEDED = {
    "papers": ["title", "usefulness", "read"],
    "findings": ["title", "status"],
    "experiments": ["question", "why", "status"],
}
ALLOWED = {
    "papers": {"usefulness": ["high", "some", "background", "none"], "read": ["full", "part", "abstract", "record"]},
    "findings": {"status": ["limits", "open", "clear", "handled"]},
    "experiments": {"status": ["planned", "running", "done", "superseded"]},
}
NO_TEXT = {
    "papers": "Missing: what the paper did and why it's relevant",
    "findings": "Missing: what was found and whether it matters here",
    "experiments": "Missing: what the result shows",
}
ASSUMED = ["Not checked", "Partly checked", "Holds", "Doesn't hold"]
MAX_CSV = 1_000_000
# A visual is a small web page written for one study: ![Title](research/visuals/errors.html)
VISUAL = re.compile(r"^!\[[^\]]*\]\(([^)\s]+\.html)\)\s*$", re.M)
VISUAL_DATA = re.compile(r"""<meta\s+name=["']data["']\s+content=["']([^"']+)["']""", re.I)
# It may run scripts, but can't load anything, reach this server or touch the page around it
VISUAL_RULES = ("sandbox allow-scripts; default-src 'none'; script-src 'unsafe-inline'; "
                "style-src 'unsafe-inline'; img-src data:; font-src data:; form-action 'none'")
IMAGES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}


# ---------- the fields at the top of a file ----------

def split_outside(text, sep=","):
    """Split on sep, but not inside quotes or brackets."""
    parts, depth, quote, start = [], 0, "", 0
    for i, c in enumerate(text):
        if quote:
            quote = "" if c == quote else quote
        elif c in "\"'" and text[:i].rstrip()[-1:] in ("", ",", ":", "[", "{"):
            quote = c
        elif c in "[{":
            depth += 1
        elif c in "]}":
            depth -= 1
        elif c == sep and depth == 0:
            parts.append(text[start:i])
            start = i + 1
    return [p.strip() for p in parts + [text[start:]] if p.strip()]


def parse_value(text):
    text = text.strip()
    if len(text) > 1 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    if text.startswith("[") and text.endswith("]"):
        return [parse_value(p) for p in split_outside(text[1:-1])]
    if text.startswith("{") and text.endswith("}"):
        pairs = [p.partition(":") for p in split_outside(text[1:-1])]
        return {k.strip().strip("\"'"): parse_value(v) for k, _, v in pairs}
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    return text


def parse_fields(lines):
    """The small part of YAML these files use: key: value, [lists], {maps} and indented maps."""
    root = {}
    stack = [(-1, root)]
    for line in lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        key, colon, value = line.strip().partition(":")
        if not colon:
            raise ValueError(f'expected "name: value" but found "{line.strip()}"')
        while indent <= stack[-1][0]:
            stack.pop()
        value = value.strip()
        if value[:1] not in "\"'" or not value:
            value = re.sub(r"(^|\s+)#.*$", "", value)
        key = key.strip().strip("\"'")
        if value:
            stack[-1][1][key] = parse_value(value)
        else:
            child = stack[-1][1][key] = {}
            stack.append((indent, child))
    return root


def read_entry(path):
    """One Markdown file as {id, fields, text, modified, problems}."""
    entry = {"id": path.stem, "fields": {}, "text": "", "problems": [], "modified": path.stat().st_mtime}
    text = path.read_text(encoding="utf-8-sig", errors="replace").replace("\r\n", "\n")
    match = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
    if match:
        text = text[match.end():]
        try:
            entry["fields"] = parse_fields(match[1].split("\n"))
        except ValueError as error:
            entry["problems"].append(f"Can't read the fields at the top: {error}")
    entry["text"] = text.strip()
    return entry


# ---------- results ----------

def inside(root, relative):
    """The path, or None if it leaves the project folder."""
    path = (root / str(relative)).resolve()
    return path if path.is_relative_to(root.resolve()) else None


def whole_lines(path):
    """The file's text, without a last line that is still being written.

    Half a row could show 13.4 as 1. A file that has been left alone keeps its last line.
    """
    modified = path.stat().st_mtime
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if not text.endswith("\n") and time.time() - modified < 5:
        text = text[:text.rfind("\n") + 1]
    return text, modified


def read_csv(root, relative):
    path = inside(root, relative)
    if not path or not path.is_file():
        raise ValueError(f"{relative} isn't there yet")
    if path.stat().st_size > MAX_CSV:
        raise ValueError(f"{relative} is over 1 MB. Point the chart at a smaller summary file")
    text, modified = whole_lines(path)
    return list(csv.DictReader(io.StringIO(text, newline=""))), modified


def number(text):
    try:
        value = float(text)
    except (TypeError, ValueError):
        return None
    return value if value == value and abs(value) != float("inf") else None


def load_chart(root, spec):
    """Only the columns the chart uses. A grid has labels on both sides and a number or word in each cell."""
    grid = isinstance(spec, dict) and spec.get("kind") == "grid"
    for key in ["file", "x", "y"] + ["value"] * grid:
        if not isinstance(spec, dict) or key not in spec:
            raise ValueError(f'the chart needs "{key}"')
    rows, modified = read_csv(root, spec["file"])
    columns = [spec[k] for k in ["x", "y", "value", "low", "high", "group", "panel"] if k in spec]
    missing = [c for c in columns if rows and c not in rows[0]]
    if missing:
        raise ValueError(f'{spec["file"]} has no column {", ".join(map(str, missing))}')
    if grid:
        points = [{"x": r[spec["x"]], "y": r[spec["y"]], "panel": r[spec["panel"]] if "panel" in spec else "",
                   "value": r[spec["value"]] if number(r[spec["value"]]) is None else number(r[spec["value"]])}
                  for r in rows if r[spec["value"]]]
        return {**spec, "points": points, "modified": modified}
    points = []
    for row in rows:
        point = {
            "x": row[spec["x"]],
            "y": number(row[spec["y"]]),
            "group": row[spec["group"]] if "group" in spec else "",
            "panel": row[spec["panel"]] if "panel" in spec else "",
        }
        if "low" in spec and "high" in spec:
            point["low"], point["high"] = number(row[spec["low"]]), number(row[spec["high"]])
        wanted = not isinstance(spec.get("series"), dict) or point["group"] in spec["series"]
        if point["y"] is not None and point["x"] is not None and wanted:
            points.append(point)
    return {**spec, "points": points, "modified": modified}


def load_progress(root, spec):
    """{count: "glob", of: 40} counts files or folders; {rows: "file.csv", of: 40} counts rows."""
    if not isinstance(spec, dict) or number(spec.get("of")) is None:
        raise ValueError('progress needs "of" and either "count" or "rows"')
    if "rows" in spec:
        path = inside(root, spec["rows"])
        done, modified = 0, None
        if path and path.is_file():
            text, modified = whole_lines(path)
            done = max(0, sum(1 for line in text.split("\n") if line.strip()) - 1)
    elif "count" in spec:
        pattern = str(spec["count"])
        if ".." in pattern or Path(pattern).is_absolute() or pattern.startswith("/"):
            raise ValueError("progress can only count files inside the project")
        found = [p.stat().st_mtime for p in root.glob(pattern)]
        done, modified = len(found), max(found, default=None)
    else:
        raise ValueError('progress needs "of" and either "count" or "rows"')
    return {"done": done, "of": int(number(spec["of"])), "modified": modified}


def load_visual(root, relative):
    """The visual as a full page, with the paper's colours, its CSV rows in `data` and its height reported."""
    path = inside(root, relative)
    if not path or path.suffix.lower() != ".html" or not path.is_file():
        raise ValueError(f"{relative} isn't there yet")
    if path.stat().st_size > MAX_CSV:
        raise ValueError(f"{relative} is over 1 MB")
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    data = {}
    for name in VISUAL_DATA.findall(text):
        rows, _ = read_csv(root, name)
        data[name] = [{k: v if number(v) is None else number(v) for k, v in row.items() if k is not None} for row in rows]
    colours = re.search(r":root \{.*?\n\}", PAGE.read_text(encoding="utf-8"), re.S)[0]
    return VISUAL_START.replace("COLOURS", colours).replace("DATA", json.dumps(data).replace("<", "\\u003c"), 1) + text


VISUAL_START = """<!DOCTYPE html><html lang="en"><meta charset="utf-8"><style>
COLOURS
* { box-sizing: border-box; }
body { margin: 0; display: flow-root; background: var(--paper); color: var(--text); font: 14px/1.5 var(--ui); }
:where(svg) { display: block; max-width: 100%; } :where(svg text) { font: 12px var(--ui); fill: var(--graphite); }
</style><script>
window.data = DATA;
addEventListener("error", e => {
  const p = document.createElement("p");
  p.style.color = "var(--alert)"; p.textContent = `This visual has an error: ${e.message}`;
  (document.body || document.documentElement).append(p);
});
addEventListener("DOMContentLoaded", () => new ResizeObserver(() =>
  parent.postMessage({ height: Math.ceil(document.body.getBoundingClientRect().height) }, "*")).observe(document.body));
</script>
"""


# ---------- the whole paper ----------

def check(entry, kind):
    for key in NEEDED[kind]:
        if not entry["fields"].get(key):
            entry["problems"].append(f"Missing: {key}")
    for key, allowed in ALLOWED[kind].items():
        value = entry["fields"].get(key)
        if value and value not in allowed:
            entry["problems"].append(f'{key} is "{value}", but should be one of {", ".join(allowed)}')
    if not entry["text"] and entry["fields"].get("status") not in ("planned", "running"):
        entry["problems"].append(NO_TEXT[kind])


def add_results(root, entry):
    """The entry's chart, progress and visuals. While an experiment is running, a missing file isn't a problem yet."""
    def attempt(name, load):
        try:
            return load()
        except (ValueError, OSError) as error:
            if entry["fields"].get("status") in ("planned", "running"):
                entry["waiting"] = str(error)
            else:
                entry["problems"].append(f"{name}: {error}")

    for key, load in [("chart", load_chart), ("progress", load_progress)]:
        if key in entry["fields"]:
            result = attempt(key.capitalize(), lambda: load(root, entry["fields"][key]))
            if result:
                entry[key] = result
    # The page reloads a visual when this changes, which it does with the file or its data
    entry["visuals"] = {}
    for path in VISUAL.findall(entry["text"]):
        page = attempt("Visual", lambda: load_visual(root, path))
        if page:
            entry["visuals"][path] = hashlib.sha1(page.encode()).hexdigest()[:12]


def add_assumptions(entry):
    """The rows of the table in assumptions.md as [assumption, status]."""
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in entry["text"].split("\n") if line.startswith("|")]
    entry["rows"] = [r[:2] for r in rows[2:] if len(r) > 1]
    if not entry["rows"]:
        entry["problems"].append("Missing: a table of assumptions, with the status in the second column")
    for name, status in entry["rows"]:
        if status not in ASSUMED:
            entry["problems"].append(f'"{name}" is marked "{status}", but should be one of {", ".join(ASSUMED)}')


def load_paper(root):
    folder = root / "research"
    paper = {"project": root.resolve().name, "exists": folder.is_dir(), **{kind: [] for kind in FOLDERS}}
    for name in SECTIONS:
        path = folder / f"{name}.md"
        paper[name] = read_entry(path) if path.is_file() else None
        if paper[name]:
            add_results(root, paper[name])
    if paper["assumptions"]:
        add_assumptions(paper["assumptions"])
    for kind, name in FOLDERS.items():
        for path in sorted((folder / name).glob("*.md")):
            entry = read_entry(path)
            check(entry, kind)
            add_results(root, entry)
            paper[kind].append(entry)
    return paper


def make_handler(root):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            # Refuse other hostnames, so a website can't reach this server through DNS tricks
            host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
            if host not in ("localhost", "127.0.0.1"):
                return self.send(403, "text/plain", b"Open this page on localhost.")
            url = urlparse(self.path)
            query = parse_qs(url.query)
            if url.path == "/":
                return self.send(200, "text/html; charset=utf-8", PAGE.read_bytes(), rules="frame-src 'self'")
            if url.path == "/api/paper":
                body = json.dumps(load_paper(root)).encode()
                version = hashlib.sha1(body).hexdigest()
                if query.get("seen") == [version]:
                    return self.send(204, "application/json", b"")
                return self.send(200, "application/json", body, version)
            if url.path == "/visual":
                try:
                    page = load_visual(root, query.get("path", [""])[0])
                except (ValueError, OSError):
                    return self.send(404, "text/plain", b"Not found")
                return self.send(200, "text/html; charset=utf-8", page.encode(), rules=VISUAL_RULES)
            if url.path == "/figure":
                path = inside(root, query.get("path", [""])[0])
                if path and path.is_file() and path.suffix.lower() in IMAGES:
                    return self.send(200, IMAGES[path.suffix.lower()], path.read_bytes())
            return self.send(404, "text/plain", b"Not found")

        def send(self, status, kind, body, version=None, rules=None):
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            if version:
                self.send_header("X-Version", version)
            if rules:
                self.send_header("Content-Security-Policy", rules)
            if status != 204:
                self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            try:
                self.wfile.write(body)
            except ConnectionError:
                pass  # the page was closed or reloaded

        def log_message(self, *args):
            pass

    return Handler


class Server(ThreadingHTTPServer):
    # On Windows, reuse would let two projects share a port and show each other's study
    allow_reuse_address = os.name != "nt"


def main():
    parser = argparse.ArgumentParser(description="Show a project's research/ folder as a living paper.")
    parser.add_argument("project", nargs="?", default=".", type=Path, help="the folder that holds research/")
    parser.add_argument("--port", type=int, default=4173)
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error(f"{args.project} is not a folder")
    try:
        server = Server(("127.0.0.1", args.port), make_handler(args.project))
    except OSError:
        parser.error(f"port {args.port} is in use, perhaps by another study. Pick another with --port")
    print(f"Showing {args.project.resolve()} at http://localhost:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
