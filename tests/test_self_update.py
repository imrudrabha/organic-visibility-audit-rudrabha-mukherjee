# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Tests for the self-checking freshness of an installed copy (scripts/self_update.py). Synthetic data, no network.

The installed copy is made from shared/ plus SKILL.md rendered from tools/SKILL.template.md, the same way
tools/build_packages.py does it, so the tests always use the current source (not an older build in skills/)."""
import contextlib, io, json, os, re, shutil, sys, tempfile, unittest, warnings
from pathlib import Path
from unittest import mock

warnings.simplefilter("ignore", ResourceWarning)
REPO = Path(__file__).resolve().parent.parent
BUILT = REPO / "skills" / "claude" / "organic-visibility-audit-rudrabha-mukherjee"
sys.path.insert(0, str(REPO / "shared" / "scripts"))
sys.path.insert(0, str(REPO / "tools"))
import self_update as su  # noqa: E402
import source_watch as sw  # noqa: E402

OFFICIAL = "https://developers.google.com/search/docs/essentials"


def make_installed_copy(dest):
    """shared/ + rendered SKILL.md, without local/ and caches (like build_packages.copy_tree_lf)."""
    shutil.copytree(REPO / "shared", dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "local"))
    template = (REPO / "tools" / "SKILL.template.md").read_text(encoding="utf-8")
    (Path(dest) / "SKILL.md").write_text(template.replace("{{PLATFORM_NOTES}}", "## Platform notes: test"),
                                         encoding="utf-8", newline="\n")


def run(skill_dir, *args):
    out = io.StringIO()
    code = 0
    with contextlib.redirect_stdout(out):
        try:
            su.main(["--skill-dir", str(skill_dir), *args])
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 1
            if not isinstance(e.code, int):
                out.write(str(e.code))
    return code, out.getvalue()


def add_pending(skill, url, kind="CONTENT"):
    p = Path(skill) / "local" / "pending.json"
    p.parent.mkdir(exist_ok=True)
    pending = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    pending.append({"kind": kind, "ref": "01", "url": url, "detail": "test"})
    p.write_text(json.dumps(pending), encoding="utf-8")


class SelfUpdate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.skill = Path(self.tmp) / "installed"
        make_installed_copy(self.skill)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_status_records_fingerprints_and_detects_tampering(self):
        code, out = run(self.skill, "status")
        self.assertIn("fingerprints recorded", out)
        code, out = run(self.skill, "status")
        self.assertIn("unchanged since installation", out)
        with open(self.skill / "scripts" / "seo_scan.py", "a", encoding="utf-8") as f:
            f.write("# tampered\n")
        code, out = run(self.skill, "status")
        self.assertIn("CHANGED since", out)
        self.assertIn("scripts/seo_scan.py", out)

    def test_version_change_is_reported_not_rebaselined(self):            # AI-03, REP-01
        run(self.skill, "status")
        with open(self.skill / "scripts" / "seo_scan.py", "a", encoding="utf-8") as f:
            f.write("# tampered\n")
        p = self.skill / "SKILL.md"
        p.write_text(re.sub(r'version: "[0-9.]+"', 'version: "9.9.9"', p.read_text(encoding="utf-8")), encoding="utf-8")
        for _ in range(2):
            code, out = run(self.skill, "status")
            self.assertIn("CHANGED", out)
            self.assertIn("SKILL.md", out)
            self.assertIn("scripts/seo_scan.py", out)
        code, out = run(self.skill, "rebaseline")
        self.assertNotEqual(code, 0)                                        # needs --yes
        code, out = run(self.skill, "rebaseline", "--yes")
        self.assertEqual(code, 0)
        code, out = run(self.skill, "status")
        self.assertIn("unchanged since installation", out)

    def test_shipped_fingerprint_list_is_used_when_present(self):
        s = su.Skill(self.skill)
        (self.skill / su.SHIPPED_FINGERPRINTS).write_text(json.dumps({"files": s.current_hashes()}), encoding="utf-8")
        code, out = run(self.skill, "status")
        self.assertIn("match the fingerprint list shipped", out)
        with open(self.skill / "scripts" / "coverage_check.py", "a", encoding="utf-8") as f:
            f.write("# tampered\n")
        code, out = run(self.skill, "status")
        self.assertIn("CHANGED compared with the shipped fingerprint list", out)
        self.assertIn("scripts/coverage_check.py", out)
        self.assertFalse((self.skill / "local" / "core-hashes.json").exists())

    def test_missing_shipped_list_warns(self):
        code, out = run(self.skill, "status")
        self.assertIn("no shipped fingerprint list", out)

    def test_old_version_is_flagged(self):
        p = self.skill / "SKILL.md"
        p.write_text(re.sub(r'released: "[0-9-]+"', 'released: "2020-01-01"', p.read_text(encoding="utf-8")), encoding="utf-8")
        code, out = run(self.skill, "status")
        self.assertIn("WARNING: this version is older", out)

    def test_notes_only_from_official_pending_pages_and_masked(self):
        code, out = run(self.skill, "note", "--url", "https://evil.example/x", "--summary", "x", "--quote", "x")
        self.assertNotEqual(code, 0)
        self.assertIn("Refused", out)
        code, out = run(self.skill, "note", "--url", "http://developers.google.com/search/docs/essentials",
                        "--summary", "x", "--quote", "x")
        self.assertNotEqual(code, 0)                                        # https only
        code, out = run(self.skill, "note", "--url", OFFICIAL, "--summary", "Rule changed", "--quote", "The rule.")
        self.assertNotEqual(code, 0)                                        # not pending
        self.assertIn("not a pending change", out)
        add_pending(self.skill, OFFICIAL)
        code, out = run(self.skill, "note", "--url", OFFICIAL, "--summary", "x", "--quote", "x", "--factors", "F999X")
        self.assertNotEqual(code, 0)                                        # unknown factor
        code, out = run(self.skill, "note", "--url", OFFICIAL, "--summary", "Contact test.person@example.com | new rule",
                        "--quote", "Sites should keep a contact page.", "--factors", "F001")
        self.assertEqual(code, 0, out)
        text = (self.skill / "local" / "LOCAL-UPDATES.md").read_text(encoding="utf-8")
        self.assertNotIn("test.person@example.com", text)
        self.assertIn("F001", text)
        self.assertIn("unconfirmed", text)
        data = json.loads((self.skill / "local" / "notes.json").read_text(encoding="utf-8"))
        self.assertEqual(data["notes"][0]["state"], "unconfirmed")

    def test_writes_only_inside_local(self):
        s = su.Skill(self.skill)
        with self.assertRaises(SystemExit):
            s.write_json(self.skill / "references" / "sources-baseline.json", {})
        before = {p: p.read_bytes() for p in (self.skill / "references").rglob("*") if p.is_file()}
        add_pending(self.skill, OFFICIAL)
        run(self.skill, "note", "--url", OFFICIAL, "--summary", "Wording changed.", "--quote", "Same rule.", "--factors", "F001")
        after = {p: p.read_bytes() for p in (self.skill / "references").rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    def test_check_finds_change_then_note_resolves_it(self):
        base = {r["url"]: r for r in json.loads((self.skill / "references" / "sources-baseline.json").read_text(encoding="utf-8"))["results"]}
        def fake(url, allowed=None):
            return {"status": 200, "final_url": url, "headers": {}, "body": b"<title>X</title><p>changed text</p>"}
        def fake_describe(body, headers):
            return ("X", "ffffffffffffffff", 12)
        with mock.patch.object(sw, "check_one", fake), mock.patch.object(sw, "describe", fake_describe):
            code, out = run(self.skill, "check", "--max", "3")
        self.assertEqual(code, 0)
        pending = json.loads((self.skill / "local" / "pending.json").read_text(encoding="utf-8"))
        self.assertTrue(pending)
        self.assertTrue(all(p["url"] in base for p in pending))
        url = pending[0]["url"]
        code, out = run(self.skill, "note", "--url", url, "--summary", "Guidance reworded; same rule.",
                        "--quote", "The rule stays the same.", "--confidence", "medium")
        self.assertEqual(code, 0, out)
        left = json.loads((self.skill / "local" / "pending.json").read_text(encoding="utf-8"))
        self.assertNotIn(url, {p["url"] for p in left})
        code, out = run(self.skill, "accept", "--all")
        self.assertNotEqual(code, 0)                                        # needs --yes
        run(self.skill, "accept", "--all", "--yes")
        self.assertEqual(json.loads((self.skill / "local" / "pending.json").read_text(encoding="utf-8")), [])

    def test_check_only_contacts_official_hosts(self):                      # AI-02, EVD-02
        seen = []
        def fake(url, allowed=None):
            seen.append(url)
            return {"status": 200, "final_url": url, "headers": {}, "body": b""}
        with mock.patch.object(sw, "check_one", fake), mock.patch.object(sw, "describe", lambda b, h: ("", "", 0)):
            run(self.skill, "check", "--max", "1000")
        s = su.Skill(self.skill)
        self.assertTrue(seen)
        self.assertEqual(set(seen), set(s.official_sources()))
        for bad in ("github.com", "arxiv.org", "ahrefs.com", "hireobi.com", "searchengineland.com", "seroundtable.com"):
            self.assertFalse(any(bad in u for u in seen), bad)
            self.assertNotIn(bad, s.allowed_hosts())

    def test_check_is_bounded_and_rolls_through_sources(self):
        seen = []
        def fake(url, allowed=None):
            seen.append(url)
            return {"status": 200, "final_url": url, "headers": {}, "body": b""}
        with mock.patch.object(sw, "check_one", fake), mock.patch.object(sw, "describe", lambda b, h: ("", "", 0)):
            run(self.skill, "check", "--max", "4")
            first = list(seen); seen.clear()
            run(self.skill, "check", "--max", "4")
        self.assertEqual(len(first), 4)
        self.assertEqual(len(seen), 4)
        self.assertFalse(set(first) & set(seen))                       # recently checked pages are skipped

    def test_redirect_to_an_unofficial_host_is_not_read_as_an_update(self):   # v2.4 audit, 4 Dec 2026
        def fake(url, allowed=None):
            return {"status": 200, "final_url": "https://evil.example/copy?token=DUMMY_SECRET_9", "headers": {},
                    "body": b"<title>X</title><p>changed</p>"}
        with mock.patch.object(sw, "check_one", fake), mock.patch.object(sw, "describe", lambda b, h: ("X", "ffffffffffffffff", 7)):
            code, out = run(self.skill, "check", "--max", "2")
        pending = self.skill / "local" / "pending.json"
        self.assertFalse(pending.exists() and json.loads(pending.read_text(encoding="utf-8")))
        self.assertNotIn("DUMMY_SECRET_9", out)

    def test_redirect_to_plain_http_is_not_read_as_an_update(self):   # v2.5 audit, 4 Dec 2026
        def fake(url, allowed=None):
            return {"status": 200, "final_url": "http://" + url.split("://", 1)[1], "headers": {},
                    "body": b"<title>X</title><p>changed</p>"}
        with mock.patch.object(sw, "check_one", fake), mock.patch.object(sw, "describe", lambda b, h: ("X", "ffffffffffffffff", 7)):
            code, out = run(self.skill, "check", "--max", "2")
        pending = self.skill / "local" / "pending.json"
        self.assertFalse(pending.exists() and json.loads(pending.read_text(encoding="utf-8")))

    def test_offline_is_reported_and_nothing_is_written(self):
        with mock.patch.object(sw, "check_one", lambda url, allowed=None: {"status": None, "error": "offline"}):
            code, out = run(self.skill, "check", "--max", "3")
        self.assertIn("Could not check the latest official pages", out)
        self.assertFalse((self.skill / "local" / "sources-state.json").exists())

    def test_builder_never_packages_a_local_folder(self):
        import build_packages as bp
        with tempfile.TemporaryDirectory() as d:
            src, dst = os.path.join(d, "src"), os.path.join(d, "dst")
            os.makedirs(os.path.join(src, "local"))
            open(os.path.join(src, "local", "LOCAL-UPDATES.md"), "w").write("private")
            open(os.path.join(src, "a.md"), "w").write("a")
            bp.copy_tree_lf(src, dst)
            self.assertFalse(os.path.exists(os.path.join(dst, "local")))


if __name__ == "__main__":
    unittest.main()
