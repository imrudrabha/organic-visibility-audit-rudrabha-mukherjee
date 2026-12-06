# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Gemini app edition (1.11.11): the Gemini app refused scripts, JSON files and the long policy texts (tested
6 December 2026), and wants SKILL.md in the zip's main folder. Conceived and created by Rudrabha Mukherjee."""
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


class GeminiAppEdition(unittest.TestCase):
    def setUp(self):
        zips = sorted((REPO / "dist").glob("*-gemini-app-v*.zip"))
        if not zips:
            self.skipTest("dist/ has no Gemini app zip (public copy: zips are attached to releases)")
        self.names = zipfile.ZipFile(zips[-1]).namelist()

    def test_skill_md_in_main_folder(self):
        self.assertIn("SKILL.md", self.names)

    def test_no_scripts_or_json(self):
        self.assertEqual([n for n in self.names if n.endswith((".py", ".json"))], [])

    def test_only_notice_and_pointer_among_policies(self):
        self.assertEqual(sorted(n for n in self.names if n.startswith("policies/")),
                         ["policies/GEMINI-APP-EDITION.md", "policies/NOTICE.md"])

    def test_catalogue_kept(self):
        self.assertIn("references/parameters.csv", self.names)


class GeminiAppNotes(unittest.TestCase):
    def test_skill_says_there_are_no_scripts(self):
        text = (REPO / "skills" / "gemini-app" / "organic-visibility-audit-rudrabha-mukherjee" / "SKILL.md")
        if not text.exists():
            self.skipTest("unpacked Gemini app skill not present")
        body = text.read_text(encoding="utf-8")
        self.assertIn("This edition has no scripts.", body)
        self.assertIn("labelled, never as auto-checked or verified", body)


if __name__ == "__main__":
    unittest.main()
