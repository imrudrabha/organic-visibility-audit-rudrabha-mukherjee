# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Every file shipped in the packages names the current version, and SKILL.md's counts match the files.

Added 4 December 2026 after a test run of the installed package found five shipped files still
naming the previous version and SKILL.md saying 20 blind spots where the file lists 21.
"""
import pathlib
import re
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]


def current_version():
    return re.search(r'^version:\s*"?([\d.]+)', (REPO / "CITATION.cff").read_text(encoding="utf-8"), re.M).group(1)


class VersionAgreement(unittest.TestCase):
    def test_shipped_files_name_only_the_current_version(self):
        cur = current_version()
        stale = []
        exclude = REPO / "public-edition" / "EXCLUDE.txt"     # pages left out of the public copy keep their own history
        left_out = set(exclude.read_text(encoding="utf-8").splitlines()) if exclude.exists() else set()
        docs = [d for d in (REPO / "docs").glob("*.md") if f"docs/{d.name}" not in left_out]
        for p in list((REPO / "shared" / "policies").rglob("*.md")) + list((REPO / "shared" / "references").rglob("*.md")) + docs:
            for line in p.read_text(encoding="utf-8").splitlines():
                if re.match(r"Version \d", line):
                    continue                   # a policy's own document version, not the skill version
                for m in re.finditer(r"(?:Organic Visibility Audit|(?<!Module )[Vv]ersion|skill version)\s*v?(1\.\d+\.\d+)", line):
                    if m.group(1) != cur:
                        stale.append(f"{p.relative_to(REPO)}: {m.group(0)}")
        self.assertEqual(stale, [], f"current version is {cur}")

    def test_blind_spot_count_matches(self):
        n = len(re.findall(r"^\|\s*B\d+\s*\|", (REPO / "shared" / "references" / "blind-spots.md").read_text(encoding="utf-8"), re.M))
        tpl = (REPO / "tools" / "SKILL.template.md").read_text(encoding="utf-8")
        self.assertIn(f"{n} known blind spots", tpl)


if __name__ == "__main__":
    unittest.main()
