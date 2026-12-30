"""python -m unittest discover tests"""
import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import serve  # noqa: E402


class Fields(unittest.TestCase):
    def parse(self, text):
        return serve.parse_fields(text.strip("\n").split("\n"))

    def test_values(self):
        fields = self.parse("""
title: "KalmanNet: a filter"
year: 2022
authors: [A. Ng, "B. Li, Jr."]
link: https://doi.org/10.1/x#part
status: done   # finished today
""")
        self.assertEqual(fields, {"title": "KalmanNet: a filter", "year": 2022, "authors": ["A. Ng", "B. Li, Jr."],
                                  "link": "https://doi.org/10.1/x#part", "status": "done"})

    def test_apostrophes_do_not_start_a_quote(self):
        self.assertEqual(self.parse("a: [it's here, second]")["a"], ["it's here", "second"])

    def test_nested(self):
        fields = self.parse("""
progress: {count: "runs/*/done.txt", of: 40}
chart:
  file: a.csv
  series: {ours: "Ours, large", base: Baseline}
why: Because
""")
        self.assertEqual(fields["progress"], {"count": "runs/*/done.txt", "of": 40})
        self.assertEqual(fields["chart"], {"file": "a.csv", "series": {"ours": "Ours, large", "base": "Baseline"}})
        self.assertEqual(fields["why"], "Because")

    def test_bad_line_is_reported(self):
        with self.assertRaises(ValueError):
            self.parse("just words")


class Project(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "project"
        self.root.mkdir()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def experiment(self, fields, text="It worked."):
        self.write("research/experiments/e.md", f"---\nquestion: Q\nwhy: W\n{fields}\n---\n{text}")
        return serve.load_paper(self.root)["experiments"][0]

    def test_no_research_folder(self):
        paper = serve.load_paper(self.root)
        self.assertFalse(paper["exists"])
        self.assertEqual(paper["experiments"], [])

    def test_missing_fields_are_listed(self):
        self.write("research/papers/a.md", "---\ntitle: T\nusefulness: great\n---\n")
        problems = " ".join(serve.load_paper(self.root)["papers"][0]["problems"])
        for expected in ["Missing: read", "Missing: what the paper did", 'usefulness is "great"']:
            self.assertIn(expected, problems)

    def test_broken_file_does_not_hide_the_rest(self):
        self.write("research/experiments/a.md", "---\nnonsense\n---\nText")
        self.write("research/experiments/b.md", "---\nquestion: Q\nwhy: W\nstatus: done\n---\nText")
        bad, good = serve.load_paper(self.root)["experiments"]
        self.assertIn("Can't read", bad["problems"][0])
        self.assertEqual(good["problems"], [])

    def test_chart_and_half_written_row(self):
        self.write("r.csv", "n,score,who,extra\n1,2.5,ours,x\n2,1.5,ours,x\n2,9,other,x\n4")
        entry = self.experiment("status: running\nchart: {file: r.csv, x: n, y: score, group: who, series: {ours: Ours}}")
        self.assertEqual([(p["x"], p["y"]) for p in entry["chart"]["points"]], [("1", 2.5), ("2", 1.5)])

    def test_unfinished_last_row_counts_once_the_file_is_left_alone(self):
        fields = "status: running\nchart: {file: r.csv, x: n, y: score}\nprogress: {rows: r.csv, of: 2}"
        self.write("r.csv", "n,score\n1,2.5\n2,1")
        entry = self.experiment(fields)
        self.assertEqual((len(entry["chart"]["points"]), entry["progress"]["done"]), (1, 1))
        os.utime(self.root / "r.csv", (1, 1))
        entry = self.experiment(fields)
        self.assertEqual((len(entry["chart"]["points"]), entry["progress"]["done"]), (2, 2))

    def test_missing_results_wait_while_running_and_warn_when_done(self):
        chart = "chart: {file: r.csv, x: n, y: score}"
        self.assertIn("isn't there yet", self.experiment(f"status: running\n{chart}")["waiting"])
        self.assertIn("isn't there yet", self.experiment(f"status: done\n{chart}")["problems"][0])

    def test_grid_keeps_numbers_and_words(self):
        self.write("r.csv", "day,hour,n\nMon,9,4\nMon,10,0\nTue,9,dropped\nTue,10,\n")
        entry = self.experiment("status: done\nchart: {file: r.csv, kind: grid, x: hour, y: day, value: n}")
        self.assertEqual([(p["x"], p["y"], p["value"]) for p in entry["chart"]["points"]], [("9", "Mon", 4), ("10", "Mon", 0), ("9", "Tue", "dropped")])
        self.assertIn('"value"', self.experiment("status: done\nchart: {file: r.csv, kind: grid, x: hour, y: day}")["problems"][0])

    def test_data_findings(self):
        self.write("r.csv", "who,n\na,1\n")
        self.write("research/data.md", "---\nchart: {file: r.csv, kind: bar, x: who, y: n}\n---\nOne table.")
        self.write("research/data/good.md", "---\ntitle: T\nstatus: limits\n---\nText")
        self.write("research/data/later.md", "---\ntitle: T\nstatus: done\n---\n")
        paper = serve.load_paper(self.root)
        self.assertEqual(paper["data"]["chart"]["points"][0]["y"], 1)
        good, later = paper["findings"]
        self.assertEqual(good["problems"], [])
        self.assertIn('status is "done"', later["problems"][0])
        self.assertIn("Missing: what was found", later["problems"][1])

    def test_assumptions(self):
        self.write("research/assumptions.md", "| A | Status | Why |\n|---|---|---|\n| Clock is right | Not checked | x |\n| No gaps | Maybe | y |")
        entry = serve.load_paper(self.root)["assumptions"]
        self.assertEqual(entry["rows"], [["Clock is right", "Not checked"], ["No gaps", "Maybe"]])
        self.assertEqual(len(entry["problems"]), 1)
        self.write("research/assumptions.md", "Just words")
        self.assertIn("Missing: a table", serve.load_paper(self.root)["assumptions"]["problems"][0])

    def test_visual_gets_its_data(self):
        self.write("r.csv", "who,n\n</script>,2.5\n")
        self.write("research/visuals/v.html", '<meta name="data" content="r.csv"><p>Hi</p>')
        self.write("research/method.md", "First.\n\n![Title](research/visuals/v.html)\n\nLast.")
        method = serve.load_paper(self.root)["method"]
        self.assertEqual(method["problems"], [])
        page = serve.load_visual(self.root, "research/visuals/v.html")
        self.assertIn('{"r.csv": [{"who": "\\u003c/script>", "n": 2.5}]}', page)
        self.assertIn("--paper: #", page)
        self.write("r.csv", "who,n\na,3\n")
        self.assertNotEqual(serve.load_paper(self.root)["method"]["visuals"], method["visuals"])

    def test_missing_visual_or_data_is_reported(self):
        text = "Text\n\n![T](research/visuals/v.html)"
        self.assertIn("isn't there yet", self.experiment("status: running", text)["waiting"])
        self.write("research/visuals/v.html", '<meta name="data" content="../secret.csv">')
        (self.root.parent / "secret.csv").write_text("n\n1\n")
        entry = self.experiment("status: done", text)
        self.assertEqual(entry["visuals"], {})
        self.assertIn("secret.csv", entry["problems"][0])

    def test_progress(self):
        for i in range(3):
            self.write(f"runs/{i}/done.txt", "")
        entry = self.experiment('status: running\nprogress: {count: "runs/*/done.txt", of: 40}')
        self.assertEqual((entry["progress"]["done"], entry["progress"]["of"]), (3, 40))
        self.write("r.csv", "a,b\n1,2\n3,4\n")
        self.assertEqual(self.experiment("status: running\nprogress: {rows: r.csv, of: 5}")["progress"]["done"], 2)

    def test_files_outside_the_project_are_refused(self):
        (self.root.parent / "secret.csv").write_text("n,score\n1,2\n")
        for fields in ["chart: {file: ../secret.csv, x: n, y: score}", 'progress: {count: "../*", of: 1}']:
            entry = self.experiment(f"status: done\n{fields}")
            self.assertNotIn("chart", entry)
            self.assertNotIn("progress", entry)
            self.assertTrue(entry["problems"])


class Server(Project):
    def setUp(self):
        super().setUp()
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), serve.make_handler(self.root))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def get(self, path, host=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port)
        connection.request("GET", path, headers={"Host": host} if host else {})
        response = connection.getresponse()
        body = response.read()
        connection.close()
        return response, body

    def test_only_sends_the_paper_again_after_a_change(self):
        self.write("research/now.md", "One")
        response, body = self.get("/api/paper")
        self.assertEqual(json.loads(body)["now"]["text"], "One")
        seen = response.getheader("X-Version")
        self.assertEqual(self.get(f"/api/paper?seen={seen}")[0].status, 204)
        self.write("research/now.md", "Two")
        self.assertEqual(self.get(f"/api/paper?seen={seen}")[0].status, 200)

    def test_figures(self):
        self.write("a.png", "x")
        self.write("notes.txt", "x")
        (self.root.parent / "b.png").write_text("x")
        self.assertEqual(self.get("/figure?path=a.png")[0].status, 200)
        for path in ["notes.txt", "../b.png", "", "missing.png"]:
            self.assertEqual(self.get(f"/figure?path={path}")[0].status, 404)

    def test_visuals_are_locked_down(self):
        self.write("research/visuals/v.html", "<p>Hi</p>")
        (self.root.parent / "b.html").write_text("x")
        response, body = self.get("/visual?path=research/visuals/v.html")
        self.assertEqual(response.status, 200)
        rules = response.getheader("Content-Security-Policy")
        self.assertIn("sandbox allow-scripts;", rules)
        self.assertIn("default-src 'none'", rules)
        for path in ["../b.html", "", "research/visuals/none.html"]:
            self.assertEqual(self.get(f"/visual?path={path}")[0].status, 404)

    def test_other_hostnames_are_refused(self):
        self.assertEqual(self.get("/api/paper", host="evil.example")[0].status, 403)


class Example(unittest.TestCase):
    def test_example_has_no_problems_or_broken_references(self):
        paper = serve.load_paper(ROOT / "examples" / "battery-soc")
        entries = paper["papers"] + paper["findings"] + paper["experiments"]
        ids = {e["id"] for e in entries} | {"assumptions"}
        self.assertEqual(len(ids), len(entries) + 1)
        for entry in entries + [paper[s] for s in serve.SECTIONS]:
            with self.subTest(entry["id"]):
                self.assertEqual(entry["problems"], [])
                because = entry["fields"].get("because_of") or []
                for reference in serve.re.findall(r"\[\[(.+?)\]\]", entry["text"]) + because:
                    self.assertIn(reference, ids)


if __name__ == "__main__":
    unittest.main()
