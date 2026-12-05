# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Every package's SKILL.md front matter is valid YAML for strict parsers.

Added 4 December 2026: ChatGPT refused to install v1.10.8 because the description held
"visibility: websites" (a colon and a space inside a plain YAML value). Lenient parsers accepted it.
"""
import pathlib
import re
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
SPECIAL_START = "!&*[]{}|>%@`,?-\"'#"


class FrontMatterYaml(unittest.TestCase):
    def test_plain_values_are_strict_yaml(self):
        files = [REPO / "tools" / "SKILL.template.md"] + sorted((REPO / "skills").glob("*/*/SKILL.md"))
        problems = []
        for f in files:
            fm = re.match(r"^---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S).group(1)
            for line in fm.splitlines():
                m = re.match(r"^\s*[A-Za-z_-]+:\s+(.+)$", line)
                if not m:
                    continue
                v = m.group(1)
                if v[0] in "\"'":
                    continue                   # quoted values may hold any character
                if ": " in v or " #" in v or v[0] in SPECIAL_START:
                    problems.append(f"{f.relative_to(REPO)}: {line[:60]}")
        self.assertEqual(problems, [])

    def test_strict_parser_when_available(self):
        try:
            import yaml                        # optional; the check above needs no package
        except ImportError:
            self.skipTest("PyYAML not installed")
        for f in sorted((REPO / "skills").glob("*/*/SKILL.md")):
            fm = re.match(r"^---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S).group(1)
            data = yaml.safe_load(fm)
            self.assertTrue(data["description"].startswith("Rudrabha Mukherjee's"))


if __name__ == "__main__":
    unittest.main()
