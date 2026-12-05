# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Regression tests for version 1.11.4 (5 December 2026): install by link when the signed-build-record
check cannot run, and the README note on coding tools versus chat apps. No network access.
"""
import pathlib
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
INSTALL = (REPO / "INSTALL-WITH-AI.md").read_text(encoding="utf-8")
README = (REPO / "README.md").read_text(encoding="utf-8")


class BuildRecordOutcomes(unittest.TestCase):
    def test_three_outcomes_are_told_apart(self):
        step = INSTALL[INSTALL.index("2. **Verify the signed build record.**"):INSTALL.index("3. **Inspect the zip")]
        self.assertIn("The check ran and passed", step)
        self.assertIn("The check ran and rejected the zip", step)
        self.assertIn("stop and install nothing", step)
        self.assertIn("The check could not run at all", step)
        self.assertIn("`gh auth status`", step)
        self.assertIn("error creating Sigstore verifier", step)
        self.assertIn("If the checksum in step 1 passed", step)
        self.assertIn("checksum-only install: the signed build record was not checked", step)

    def test_unclear_case_stops(self):
        self.assertIn("If you cannot tell which case it is, treat it as a rejection and stop.", INSTALL)


class WhichWayNote(unittest.TestCase):
    def test_readme_names_both_routes_near_the_top(self):
        i = README.index("**Which way to install?**")
        self.assertLess(i, README.index("## Start in three steps"))
        note = README[i:README.index("## Start in three steps")]
        self.assertIn("Follow its INSTALL-WITH-AI.md.", note)
        self.assertIn("cannot install anything from a link", note)
        for app in ("Claude Code", "Codex", "Antigravity", "ChatGPT", "Gemini apps"):
            self.assertIn(app, note)


if __name__ == "__main__":
    unittest.main()
