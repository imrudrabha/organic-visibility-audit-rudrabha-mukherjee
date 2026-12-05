# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""The interactive guide and the install-by-link instructions must stay safe and true. No network."""
import re, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GUIDE = (REPO / "docs" / "guide.html").read_text(encoding="utf-8")
INSTALL = (REPO / "INSTALL-WITH-AI.md").read_text(encoding="utf-8")
NAME = "organic-visibility-audit-rudrabha-mukherjee"


class Guide(unittest.TestCase):
    def test_guide_loads_nothing_from_outside(self):
        """Works offline and tells no outside server who opened it."""
        loads = re.findall(r"""(?:src|srcset)\s*=\s*["'](?:https?:)?//[^"']+|<link[^>]+href\s*=\s*["'](?:https?:)?//[^"']+|@import|url\(\s*["']?(?:https?:)?//""", GUIDE, re.I)
        self.assertEqual(loads, [])
        for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "eval(", "document.write"):
            self.assertNotIn(call, GUIDE, call)

    def test_guide_files_exist_and_no_version_is_baked_in(self):
        for rel in re.findall(r"""src="(\.\./[^"]+)\"""", GUIDE):
            self.assertTrue((REPO / "docs" / rel).resolve().exists(), rel)
        self.assertIsNone(re.search(r"\bv?\d+\.\d+\.\d+\b", re.sub(r"<style>.*?</style>", "", GUIDE, flags=re.S)))   # nothing to go stale

    def test_guide_cleans_what_the_reader_types(self):
        self.assertIn("textContent", GUIDE)
        self.assertNotRegex(GUIDE, r"innerHTML\s*=\s*[^;]*\b(repo|site)\b")     # typed text never becomes HTML


class Tracked(unittest.TestCase):
    def test_files_the_readme_links_to_are_in_git(self):
        """A file that exists only on the owner's computer (for example one hidden by .gitignore) must fail here,
        not later on the runner (learning L46)."""
        import subprocess
        tracked = set(subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines())
        import posixpath
        pages = ["README.md", "INSTALL-WITH-AI.md"] + sorted(x for x in tracked if x.startswith("docs/") and x.count("/") == 1 and x.endswith(".md"))
        self.assertIn("docs/README.md", pages)
        missing = []
        for page in pages:
            text = (REPO / page).read_text(encoding="utf-8")
            links = set(re.findall(r"""(?:src|href|srcset)="([^"#:]+)(?=["#])""", text)) | set(re.findall(r"\]\(([^)#:\s]+)(?=[)#])", text))
            for x in links:
                target = posixpath.normpath(posixpath.join(posixpath.dirname(page), x))
                if not x.endswith("/") and target not in tracked and f"public-edition/{target}" not in tracked:   # public-only files live in public-edition/
                    missing.append(f"{page} -> {x}")
        self.assertEqual(sorted(missing), [])
        for must in ("docs/guide.html", "INSTALL-WITH-AI.md", "assets/rudrabha-mukherjee.png"):
            self.assertIn(must, tracked)

    def test_every_picture_and_badge_is_a_link(self):
        """On GitHub a picture without a link opens the bare image file when clicked (learning L49)."""
        for page in ["README.md"] + sorted(x.relative_to(REPO).as_posix() for x in (REPO / "docs").glob("*.md")):
            text = (REPO / page).read_text(encoding="utf-8")
            inside = sum(len(re.findall(r"<img\b", block)) for block in re.findall(r"<a\b[^>]*\bhref=.*?</a>", text, re.S))
            self.assertEqual(inside, len(re.findall(r"<img\b", text)), page)
            for href in re.findall(r"""<a href="([^"]+)" title=""", text):
                path = href.split("#")[0]
                if path and not path.startswith("https://"):
                    self.assertTrue((REPO / page).parent.joinpath(path).exists(), f"{page} -> {href}")

    def test_no_link_promises_a_page_that_github_shows_as_code(self):
        """GitHub never draws an HTML file of a repository; a click shows its source code (learning L53)."""
        for page in ["README.md", "INSTALL-WITH-AI.md"] + sorted(x.relative_to(REPO).as_posix() for x in (REPO / "docs").glob("*.md")):
            for line in (REPO / page).read_text(encoding="utf-8").splitlines():
                if re.search(r"""(href="|\]\()[^")]*\.html\b""", line) and "https://" not in line:
                    self.assertIn("download it", line, f"{page}: {line[:80]}")

    def test_licence_page_names_all_three_licences(self):
        """GitHub's licence tab shows the root licence file. It must not suggest that everything is Apache-2.0."""
        self.assertFalse((REPO / "LICENSE").exists())
        text = (REPO / "LICENSE.md").read_text(encoding="utf-8")
        for target in ("LICENSES/Apache-2.0.txt", "LICENSES/CC-BY-4.0.txt", "LICENSES/LicenseRef-Portrait-All-Rights-Reserved.txt", "NOTICE", "REUSE.toml"):
            self.assertIn(f"]({target})", text)
            self.assertTrue((REPO / target).exists(), target)
        self.assertIn("All rights reserved", text)

    def test_diagrams_are_picture_files_not_mermaid_text(self):
        """GitHub did not draw the Mermaid diagrams on the live page (learning L48). Diagrams are SVG files in assets/."""
        for page in ["README.md", "INSTALL-WITH-AI.md"] + sorted(x.relative_to(REPO).as_posix() for x in (REPO / "docs").glob("*.md")):
            self.assertNotIn("```mermaid", (REPO / page).read_text(encoding="utf-8"), page)


class InstallByLink(unittest.TestCase):
    def test_folders_and_packages_match_the_builder(self):
        for package, folder in (("claude", "~/.claude/skills/"), ("chatgpt", "~/.agents/skills/"), ("gemini", "~/.gemini/skills/")):
            self.assertRegex(INSTALL, rf"`{package}` \| `{re.escape(folder)}`")
            self.assertTrue((REPO / "skills" / package / NAME / "SKILL.md").exists(), package)
            self.assertTrue((REPO / "skills" / package / NAME / "references" / "core-fingerprints.json").exists(), package)

    def test_antigravity_has_its_own_global_folder(self):
        """Antigravity's global folder is not Gemini CLI's (official page, 3 December 2026)."""
        self.assertRegex(INSTALL, r"\| Antigravity \| `gemini` \| `~/\.gemini/config/skills/` \|")
        self.assertNotIn("Gemini CLI or Antigravity CLI", INSTALL + (REPO / "docs" / "install.md").read_text(encoding="utf-8"))

    def test_released_date_matches_the_changelog(self):
        months = "January February March April May June July August September October November December".split()
        m = re.search(r"^## (\d+\.\d+\.\d+) \((\d+) (\w+) (\d{4})\)", (REPO / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
        want = f"{m.group(4)}-{months.index(m.group(3)) + 1:02d}-{int(m.group(2)):02d}"
        head = (REPO / "skills" / "claude" / NAME / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn(f'version: "{m.group(1)}"', head)
        self.assertIn(f'released: "{want}"', head)
        self.assertIn(f'date-released: "{want}"', (REPO / "CITATION.cff").read_text(encoding="utf-8"))

    def test_the_verify_line_is_the_real_program_output(self):
        line = "Core files: match the fingerprint list shipped with this package."
        self.assertIn(line, INSTALL)
        self.assertIn(line, (REPO / "shared" / "scripts" / "self_update.py").read_text(encoding="utf-8"))

    def test_safety_rules_are_present(self):
        for must in ("Install only if the person asked", "Never overwrite", "If any check fails, stop", "do not use administrator rights",
                     "A link alone is not a request"):
            self.assertIn(must, INSTALL, must)
        self.assertNotRegex(INSTALL, r"curl[^\n]*\|\s*(ba)?sh|Invoke-Expression|iex\b")    # never "download and run"


if __name__ == "__main__":
    unittest.main()
