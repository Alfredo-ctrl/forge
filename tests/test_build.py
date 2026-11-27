"""Run build_site.py on a throwaway copy and check what it generates."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest


class TestBuildSite(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for name in ("apps.json", "README.md", "docs", "scripts"):
            src = os.path.join(root, name)
            dst = os.path.join(self.tmp, name)
            if os.path.isdir(src):
                shutil.copytree(src, dst)
            else:
                shutil.copy2(src, dst)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_build(self):
        res = subprocess.run(
            [sys.executable, "scripts/build_site.py"],
            capture_output=True, text=True, cwd=self.tmp)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_build_writes_readme_and_index(self):
        with open(os.path.join(self.tmp, "apps.json"), encoding="utf-8") as f:
            apps = json.load(f)["apps"]
        self.run_build()
        with open(os.path.join(self.tmp, "README.md"), encoding="utf-8") as f:
            readme = f.read()
        self.assertIn(f"<!-- COUNT -->{len(apps)}<!-- /COUNT -->", readme)
        for app in apps:
            self.assertIn(app["tagline"], readme)
        with open(os.path.join(self.tmp, "docs", "index.html"), encoding="utf-8") as f:
            index = f.read()
        for app in apps:
            self.assertIn(app["name"], index)
            self.assertIn(app["tagline"], index)
        self.assertIn('<script src="app.js"></script>', index)
        self.assertIn("Edit files", index)

    def test_build_is_deterministic(self):
        self.run_build()
        with open(os.path.join(self.tmp, "README.md"), encoding="utf-8") as f:
            readme1 = f.read()
        with open(os.path.join(self.tmp, "docs", "index.html"), encoding="utf-8") as f:
            index1 = f.read()
        self.run_build()
        with open(os.path.join(self.tmp, "README.md"), encoding="utf-8") as f:
            readme2 = f.read()
        with open(os.path.join(self.tmp, "docs", "index.html"), encoding="utf-8") as f:
            index2 = f.read()
        self.assertEqual(readme1, readme2)
        self.assertEqual(index1, index2)


if __name__ == "__main__":
    unittest.main()
