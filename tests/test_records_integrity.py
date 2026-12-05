# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Shape of the record tables (learning L32): every Markdown table in shared/records has rows with the same number of
cells as its header, learning IDs are unique and newest first, and versions appear once in the version history."""
import re, unittest
from pathlib import Path

RECORDS = Path(__file__).resolve().parent.parent / "shared" / "records"
SPLIT = re.compile(r"(?<!\\)\|")          # a cell may contain an escaped pipe: \|


def tables(text):
    """Yield (header_line_no, [row lines]) for every Markdown table."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and re.fullmatch(r"\|(\s*:?-+:?\s*\|)+", lines[i + 1].strip()):
            start, rows = i + 1, [lines[i]]
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            yield start, rows
        else:
            i += 1


class Records(unittest.TestCase):
    def test_every_table_row_has_the_header_cell_count(self):
        for f in sorted(RECORDS.glob("*.md")):
            for line_no, rows in tables(f.read_text(encoding="utf-8")):
                want = len(SPLIT.split(rows[0]))
                bad = [r[:60] for r in rows if len(SPLIT.split(r)) != want]
                self.assertEqual(bad, [], f"{f.name}, table at line {line_no}")

    def test_learning_ids_are_unique_and_newest_first(self):
        text = (RECORDS / "LEARNINGS-LOG.md").read_text(encoding="utf-8")
        ids = [int(x) for x in re.findall(r"^\| L(\d+) \|", text, re.M)]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(ids, sorted(ids, reverse=True))

    def test_each_version_once_in_the_history(self):
        text = (RECORDS / "CHANGELOG.md").read_text(encoding="utf-8")
        versions = re.findall(r"^\| (\d+\.\d+\.\d+) \|", text, re.M)
        self.assertTrue(versions)
        self.assertEqual(len(versions), len(set(versions)))


if __name__ == "__main__":
    unittest.main()
