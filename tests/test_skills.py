"""python -m unittest discover tests"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import serve  # noqa: E402


class Skills(unittest.TestCase):
    def test_each_skill_is_named_after_its_folder_and_its_links_exist(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual([s.parent.name for s in skills], ["project-page", "research"])
        for skill in skills:
            entry = serve.read_entry(skill)
            self.assertEqual(entry["problems"], [])
            self.assertEqual(entry["fields"]["name"], skill.parent.name)
            self.assertTrue(entry["fields"]["description"])
            for link in re.findall(r"\]\((?!https?:)([^)]+)\)", entry["text"]):
                self.assertTrue((skill.parent / link).is_file(), f"{skill.parent.name}: {link}")


if __name__ == "__main__":
    unittest.main()
