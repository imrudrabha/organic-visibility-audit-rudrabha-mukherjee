# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Regression tests for version 1.11.6 (6 December 2026): Gemini app install steps end with the Create button."""
import pathlib
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]


def read(rel):
    return (REPO / rel).read_text(encoding="utf-8")


class GeminiAppSteps(unittest.TestCase):
    def test_install_guide_ends_with_create_and_checks_installed(self):
        text = read("docs/install.md")
        gem = text[text.index("- **Gemini app**"):text.index("- **Gemini CLI:**")]
        self.assertIn("click **Create** at the top to save", gem)
        self.assertIn("Leave without saving?", gem)
        self.assertIn("**Installed**", gem)
        self.assertIn("unzipped folder", gem)

    def test_readme_and_install_with_ai_name_the_create_button(self):
        for rel in ("README.md", "INSTALL-WITH-AI.md"):
            self.assertIn("**Create**", read(rel), rel)
        self.assertNotIn("upload the `-gemini-` zip (web or Mac app)", read("README.md"))

    def test_gemini_package_notes(self):
        text = read("tools/build_packages.py")
        self.assertIn("then click Create to save", text)
        self.assertNotIn("upload the zip (web or Mac app) under Customize > Skills", text)


if __name__ == "__main__":
    unittest.main()
