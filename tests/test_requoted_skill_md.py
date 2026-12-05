# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""An installed copy whose SKILL.md was only re-quoted by an app still passes the core-file check.

Added 4 December 2026: two audits run in the Claude app reported "SKILL.md changed", because the app
re-saved the description with quote marks around it. No word had changed. A changed word must still be caught.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
NAME = "organic-visibility-audit-rudrabha-mukherjee"


def status(folder):
    p = subprocess.run([sys.executable, "-I", "scripts/self_update.py", "status"], cwd=folder,
                       capture_output=True, text=True, encoding="utf-8")
    return p.stdout + p.stderr


class RequotedSkillMd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.pkg = pathlib.Path(self.tmp) / NAME
        shutil.copytree(REPO / "skills" / "claude" / NAME, self.pkg, ignore=shutil.ignore_patterns("__pycache__", "local"))
        self.md = self.pkg / "SKILL.md"
        self.text = self.md.read_text(encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def edit_description(self, fn):
        lines = self.text.split("\n")
        i = next(n for n, x in enumerate(lines) if x.startswith("description: "))
        lines[i] = "description: " + fn(lines[i][len("description: "):])
        self.md.write_text("\n".join(lines), encoding="utf-8")

    def test_unchanged_copy_passes(self):
        self.assertIn("Core files: match", status(self.pkg))

    def test_double_quotes_added_by_an_app_pass(self):
        self.edit_description(lambda d: '"' + d.replace("\\", "\\\\").replace('"', '\\"') + '"')
        self.assertIn("Core files: match", status(self.pkg))

    def test_single_quotes_added_by_an_app_pass(self):
        self.edit_description(lambda d: "'" + d.replace("'", "''") + "'")
        self.assertIn("Core files: match", status(self.pkg))

    def test_a_changed_word_is_still_caught(self):
        self.edit_description(lambda d: '"' + d.replace("Never promises rankings.", "Promises rankings.") + '"')
        out = status(self.pkg)
        self.assertIn("CHANGED", out)
        self.assertIn("SKILL.md", out)

    def test_a_changed_body_line_is_still_caught(self):
        self.md.write_text(self.text.replace("Evidence first.", "Evidence optional."), encoding="utf-8")
        self.assertIn("CHANGED", status(self.pkg))


if __name__ == "__main__":
    unittest.main()
