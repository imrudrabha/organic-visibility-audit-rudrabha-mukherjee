# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""The public copy has no broken links: no page links to a file that the copy leaves out or that does not exist.

The public copy is: every file tracked by Git, minus the paths in public-edition/EXCLUDE.txt, with the files in
public-edition/ placed at their own paths. When this test runs inside the public copy itself (no EXCLUDE.txt), it
simply checks the tracked files. No network."""
import posixpath, re, subprocess, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
EXCLUDE_FILE = REPO / "public-edition" / "EXCLUDE.txt"
LINK_RE = [re.compile(r"""(?:src|href|srcset)\s*=\s*["']([^"'#:]+)(?=["'#])"""), re.compile(r"\]\(([^)#:\s]+)(?=[)#])")]
NAMED = ("docs/maintaining.md", "maintaining.md", "AGENTS.md", "check_zero_minutes", "test_zero_minutes",
         "test_private_only", "private-history", "docs/reviews")


def excludes():
    if not EXCLUDE_FILE.exists():
        return []
    return [line.strip() for line in EXCLUDE_FILE.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")]


def is_excluded(rel, rules):
    return any(rel == r or (r.endswith("/") and rel.startswith(r)) for r in rules)


def public_files():
    """{public path: path in this working tree}"""
    tracked = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
    rules = excludes()
    out = {rel: rel for rel in tracked if not is_excluded(rel, rules)}
    for rel in tracked:
        if rel.startswith("public-edition/") and rel != "public-edition/EXCLUDE.txt":
            out[rel[len("public-edition/"):]] = rel
    return out


class PublicLinks(unittest.TestCase):
    def test_exclude_list_names_the_private_parts(self):
        if not EXCLUDE_FILE.exists():
            self.skipTest("inside the public copy")
        rules = excludes()
        for must in ("AGENTS.md", ".github/", "dist/", "docs/reviews/", "docs/maintaining.md", "docs/private-history/",
                     "public-edition/", "tools/check_zero_minutes.py", "tests/test_zero_minutes.py", "tests/test_private_only.py"):
            self.assertIn(must, rules)

    def test_public_copy_has_the_public_workflows_and_ignore_rules(self):
        files = public_files()
        for must in (".github/workflows/tests.yml", ".github/workflows/release.yml", ".gitignore"):
            self.assertIn(must, files)
        self.assertFalse([f for f in files if f.startswith(".github/") and not f.startswith(".github/workflows/")])
        ignore = (REPO / files[".gitignore"]).read_text(encoding="utf-8").splitlines()
        for must in ("dist/", "release-files/"):
            self.assertIn(must, ignore)
        for line in (REPO / ".gitignore").read_text(encoding="utf-8").splitlines():
            self.assertIn(line, ignore, "the public .gitignore must keep every rule of the working one")

    def test_no_tracked_file_is_hidden_by_the_public_ignore_rules(self):
        """A tracked file that the public .gitignore matches would be missing from a fresh public repository
        (found in the 1.11.0 dry run: the YouTube API sample used by the tests)."""
        files = public_files()
        ignore = REPO / files[".gitignore"]
        hidden = subprocess.run(["git", "-C", str(REPO), "ls-files", "-ci", f"--exclude-from={ignore}"],
                                capture_output=True, text=True, check=True).stdout.splitlines()
        self.assertEqual([h for h in hidden if h in files], [])

    def test_no_public_page_links_to_a_missing_or_left_out_file(self):
        files = public_files()
        broken = []
        for pub, src in sorted(files.items()):
            if not pub.endswith((".md", ".html")):
                continue
            text = (REPO / src).read_text(encoding="utf-8")
            for rx in LINK_RE:
                for x in set(rx.findall(text)):
                    if x.startswith(("mailto", "data", "javascript")) or x.endswith("/"):
                        continue
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(pub), x.strip()))
                    if target not in files:
                        broken.append(f"{pub} -> {x}")
        self.assertEqual(broken, [])

    def test_no_public_file_names_a_left_out_file(self):
        files = public_files()
        found = []
        for pub, src in sorted(files.items()):
            if pub == "tests/test_public_links.py" or not pub.endswith((".md", ".html", ".py", ".yml", ".toml", ".cff", ".txt", ".json", ".csv")):
                continue
            for n, line in enumerate((REPO / src).read_text(encoding="utf-8").splitlines(), 1):
                for name in NAMED:
                    if name in line:
                        found.append(f"{pub}:{n}: {name}")
        self.assertEqual(found, [])


if __name__ == "__main__":
    unittest.main()
