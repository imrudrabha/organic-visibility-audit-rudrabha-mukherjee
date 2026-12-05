# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""The tool is named only by its full name. The old short code is never shipped.

Added 5 December 2026 (version 1.11.1): the short code used before names a common lab test,
so it was dropped. Only lines that explain the change ("short code") may still mention it.
"""
import pathlib
import subprocess
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
OLD = ["RM-" + "OVA", "RM" + "OVA", "rm-" + "ova"]


def public_files():
    exclude = REPO / "public-edition" / "EXCLUDE.txt"
    rules = [x.strip() for x in exclude.read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")] if exclude.exists() else []
    listed = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
    for rel in listed:
        if any(rel == r or (r.endswith("/") and rel.startswith(r)) for r in rules):
            continue
        p = REPO / rel
        if p.suffix.lower() in (".png", ".zip") or not p.is_file():
            continue
        yield rel, p


class FullName(unittest.TestCase):
    def test_old_short_code_is_not_shipped(self):
        hits = []
        for rel, p in public_files():
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if any(o in line for o in OLD) and "short code" not in line:
                    hits.append(f"{rel}:{n}")
        self.assertEqual(hits, [])

    def test_user_agent_is_the_package_name(self):
        text = (REPO / "shared" / "scripts" / "seo_scan.py").read_text(encoding="utf-8")
        self.assertIn('UA = "organic-visibility-audit-rudrabha-mukherjee/', text)


if __name__ == "__main__":
    unittest.main()
