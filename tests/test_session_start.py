"""python -m unittest discover tests"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK = ROOT / "hooks" / "session_start.py"


def run(project):
    done = subprocess.run([sys.executable, "-B", str(HOOK)], input="{}", capture_output=True, text=True,
                          env={**os.environ, "CLAUDE_PROJECT_DIR": str(project)})
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"] if done.stdout else ""


class SessionStart(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, path, text):
        path = self.root / "research" / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_says_nothing_without_a_study(self):
        self.assertEqual(run(self.root), "")

    def test_example_study(self):
        text = run(ROOT / "examples" / "battery-soc")
        for part in ["Next: Check whether the large model", "revach2022: KalmanNet", "cold-low-charge: There is no driving", "stands for all of them (not checked)", "ekf-cold: Why does the Kalman filter"]:
            self.assertIn(part, text)
        self.assertNotIn("${", text)
        self.assertNotIn("What would answer it", text)

    def test_points_to_the_lessons(self):
        """They live outside the plugin, because an update replaces the plugin's folder."""
        self.assertIn("~/living-paper/lessons.md", run(ROOT / "examples" / "battery-soc"))

    def test_running_first_with_progress(self):
        self.write("experiments/new.md", "---\nquestion: Newer?\nstatus: done\ndate: 2026-12-20\n---\nYes.")
        self.write("experiments/old.md", "---\nquestion: Older?\nstatus: running\ndate: 2026-12-01\nprogress: {count: \"runs/*\", of: 4}\n---\n")
        (self.root / "runs" / "a").mkdir(parents=True)
        text = run(self.root)
        self.assertIn("old: Older? (running, 1 of 4 done)", text)
        self.assertLess(text.index("old: Older?"), text.index("new: Newer?"))

    def test_big_study_stays_under_the_limit(self):
        """Claude Code cuts anything over 10,000 characters down to a preview."""
        self.write("now.md", "word " * 5000)
        self.write("question.md", "word " * 5000)
        for i in range(200):
            self.write(f"papers/paper{i}.md", f"---\ntitle: {'A fairly long title ' * 5}\nusefulness: high\nread: full\n---\nText")
            self.write(f"data/found{i}.md", f"---\ntitle: {'A fairly long finding ' * 4}\nstatus: limits\n---\nText")
            self.write(f"experiments/test{i}.md", f"---\nquestion: {'A fairly long question ' * 4}\nstatus: done\n---\nText")
        self.write("assumptions.md", "| A | S |\n|---|---|\n" + f"| {'A fairly long assumption ' * 4} | Not checked |\n" * 50)
        text = run(self.root)
        self.assertLess(len(text), 10_000)
        self.assertIn("and 190 more in research/papers", text)
        self.assertIn("## How this study is run", text)


if __name__ == "__main__":
    unittest.main()
