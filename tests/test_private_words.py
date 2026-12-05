# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Tests for tools/check_private_words.py. Uses synthetic words only; the real list never enters the repository."""
import sys, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import check_private_words as c  # noqa: E402


class PrivateWords(unittest.TestCase):
    def test_word_is_found_case_insensitively_and_not_printed(self):
        hits = c.scan_text("Runs on the ZebraBook runner.\nok line", ["zebrabook"])
        self.assertEqual(hits, [(1, "private word #1")])
        self.assertNotIn("zebrabook", str(hits).lower())

    def test_not_inside_other_words(self):
        self.assertEqual(c.scan_text("prezebrabook and unzebrabooked", ["zebrabook"]), [])

    def test_hidden_and_joined_forms_are_caught(self):
        """Audit findings SEC-05 and OSINT-05."""
        w = ["zebrabook"]
        for line in ("ZebrabookPro runner", "zebrabook15 runner", "MyZebrabook laptop", "zebr\u0430book", "\uff5aebrabook",
                     "zebra\u200bbook", "zebra\u00adbook", "zebra%62ook", "zebrabookshelf"):
            self.assertTrue(c.scan_text(line, w), repr(line))

    def test_more_path_forms_are_caught(self):
        name = "some" + "one"
        for line in ("C:/" + "Users/" + name + "/x", "C:\\" + "Users/" + name, "C:\\\\" + "Users\\\\" + name,
                     "/" + "Users/" + name + "/x", "file:///C:/" + "Users/" + name + "/x"):
            self.assertTrue(c.scan_text(line, []), line)
        for line in ("C:/Users/<you>/x", "/Users/Shared/x", "https://example.com/Users/list"):
            self.assertEqual(c.scan_text(line, []), [], line)

    def test_numeric_noreply_address_is_caught(self):
        self.assertTrue(c.scan_text("Author: x <12345" + "+someone@users.noreply.github.com>", []))
        self.assertEqual(c.scan_text("Author: x <someone@users.noreply.github.com>", []), [])

    def test_secret_like_tokens_are_caught(self):
        fake = "ghp" + "_" + "A" * 36                    # assembled at run time; not a real token
        self.assertTrue(c.scan_text("token = " + fake, []))
        self.assertTrue(c.scan_text("key=" + "AI" + "za" + "B" * 35, []))
        self.assertEqual(c.scan_text("ghp_short and AIza-not-a-key", []), [])

    def test_utf16_latin1_zip_and_file_names(self):
        import io, zipfile
        w = ["zebrabook"]
        self.assertTrue(c.scan_bytes("a.md", "runs on zebrabook\n".encode("utf-16"), w))
        self.assertTrue(c.scan_bytes("b.txt", "caf\xe9 zebrabook\n".encode("latin-1"), w))
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("a.txt", "runs on zebrabook\n" * 50)
        self.assertTrue(c.scan_bytes("pkg.zip", b.getvalue(), w))
        self.assertTrue(c.scan_text("zebrabook-notes.txt", w))

    def test_personal_user_paths_are_refused(self):
        name = "some" + "one"                       # assembled at run time so this file holds no literal path
        for line in ("C:" + "\\Users\\" + name + "\\Documents", "/c/" + "Users/" + name + "/x", "/" + "home/" + name + "/x"):
            self.assertTrue(c.scan_text(line, []), line)
        for line in (r"C:\Users\<you>\.cache", r"C:\actions-runner\run.cmd", "/home/runner/work"):
            self.assertEqual(c.scan_text(line, []), [], line)

    def test_no_private_list_is_stored_in_the_repository(self):
        tracked = [p.as_posix() for p in c.tracked_files(REPO)]
        self.assertFalse(any(p.endswith("private-words") for p in tracked))

    def test_repository_has_no_personal_paths(self):
        for p in c.tracked_files(REPO):
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            self.assertEqual(c.scan_text(text, []), [], p.as_posix())


if __name__ == "__main__":
    unittest.main()
