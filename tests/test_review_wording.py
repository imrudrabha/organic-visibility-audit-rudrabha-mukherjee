# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Records never call an AI-assisted review an independent or human audit.

Added 4 December 2026 after an outside reputational review found "three outside audits" and
"Second, independent review" in the shipped records. Widened in 1.11.0: "adversarial audit", "audit fixes" and
"outside audit report" are refused too, unless the same line says the review was AI-assisted.
"""
import pathlib
import re
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
BAD = re.compile(r"outside audits?\b|independent (?:review|audit)|human audits?\b"
                 r"|adversarial(?: emulation)? audits?\b|audit fixes\b|(?:outside|external|security|adversarial) audit reports?\b", re.I)
OK = re.compile(r"not (?:an? )?independent|not independent or human|not human|AI-assisted", re.I)


class ReviewWording(unittest.TestCase):
    def test_records_and_docs_describe_reviews_accurately(self):
        # Every Markdown file in the repository, including the generated packages, except the folder of outside review reports (only in the working repository)
        # (outside reports kept word for word, which quote the wording they criticise). A pattern check only:
        # it cannot judge meaning, so it guards the known wordings, not every possible misleading phrase.
        skip = {".git", "dist", "__pycache__"}
        files = [p for p in REPO.rglob("*.md") if not skip & set(p.relative_to(REPO).parts)
                 and p.relative_to(REPO).parts[:2] != ("docs", "reviews")]
        self.assertGreater(len(files), 40)
        problems = []
        for f in files:
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if BAD.search(line) and not OK.search(line):
                    problems.append(f"{f.relative_to(REPO)}:{n}: {line.strip()[:80]}")
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
