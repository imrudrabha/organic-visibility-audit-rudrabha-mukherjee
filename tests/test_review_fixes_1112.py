# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Regression tests for the AI-assisted review (ChatGPT) of v1.11.1 (5 December 2026). Every test failed on 1.11.1.

The redirect tests count the addresses actually contacted, not only the results accepted. No network access.
"""
import json
import pathlib
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "shared" / "scripts"))

import seo_scan as s        # noqa: E402
import source_watch as sw   # noqa: E402


def fake_server(routes, calls):
    """_one_request stand-in: routes maps address -> (status, headers, body). Records every address contacted."""
    def one(url, method, max_bytes):
        calls.append(url)
        st, hd, body = routes.get(url, (404, {"content-type": "text/html"}, b"missing"))
        return st, hd, body, False, None, 1, 1
    return one


class ScopeBeforeEveryRequest(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.p = [mock.patch.object(s, "DELAY", 0)]
        for p in self.p:
            p.start()

    def tearDown(self):
        for p in self.p:
            p.stop()

    def test_redirect_off_site_is_reported_not_fetched(self):
        routes = {"https://e.test/a": (301, {"location": "https://other.test/x"}, b"")}
        with mock.patch.object(s, "_one_request", fake_server(routes, self.calls)):
            r = s.fetch("https://e.test/a", allow=s.same_site_scope("e.test"))
        self.assertTrue(r["out_of_scope"])
        self.assertEqual(self.calls, ["https://e.test/a"], "the off-site address was contacted")

    def test_www_variant_stays_in_scope(self):
        routes = {"https://e.test/": (301, {"location": "https://www.e.test/"}, b""),
                  "https://www.e.test/": (200, {"content-type": "text/html"}, b"ok")}
        with mock.patch.object(s, "_one_request", fake_server(routes, self.calls)):
            r = s.fetch("https://e.test/", allow=s.same_site_scope("e.test"))
        self.assertEqual(r["status"], 200)

    def test_crawl_redirect_to_disallowed_path_is_not_fetched(self):
        g, _ = s.parse_robots("User-agent: *\nDisallow: /private/\n")
        routes = {"https://e.test/a": (302, {"location": "https://e.test/private/x"}, b""),
                  "https://e.test/b": (302, {"location": "https://other.test/y"}, b"")}
        with mock.patch.object(s, "_one_request", fake_server(routes, self.calls)):
            out = s.crawl("https://e.test/", ["https://e.test/a", "https://e.test/b"], 10, g, "ok")
        self.assertEqual(self.calls, ["https://e.test/a", "https://e.test/b"])
        sample = json.dumps(out)
        self.assertIn("robots.txt disallows", sample)
        self.assertIn("another origin", sample)

    def test_sitemap_on_another_host_is_not_fetched(self):
        robots = b"User-agent: *\nAllow: /\nSitemap: https://cdn.other.test/sitemap.xml\n"
        routes = {"https://e.test/robots.txt": (200, {"content-type": "text/plain"}, robots)}
        with mock.patch.object(s, "_one_request", fake_server(routes, self.calls)):
            res, _extra = s.analyse_site("https://e.test", "/")
        self.assertFalse([c for c in self.calls if "other.test" in c], "an off-site sitemap was contacted")
        f107 = [r for r in res if r["id"] == "F107"][0]
        self.assertEqual(f107["status"], "NOT-VERIFIABLE")

    def test_start_page_redirecting_off_site_is_explained(self):
        routes = {"https://e.test/": (301, {"location": "https://elsewhere.test/"}, b"")}
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(s, "_one_request", fake_server(routes, self.calls)), \
                mock.patch.object(sys, "argv", ["seo_scan.py", "--url", "https://e.test/", "--out", str(pathlib.Path(d) / "o.json")]):
            s.main()
            rep = json.loads((pathlib.Path(d) / "o.json").read_text(encoding="utf-8"))
        self.assertEqual(self.calls, ["https://e.test/"])
        self.assertTrue(any("outside the audited site" in x for x in rep["limitations"]))


class FreshnessOnlyOfficialHttps(unittest.TestCase):
    def test_unofficial_or_http_redirect_is_never_contacted(self):
        calls = []
        routes = {"https://developers.google.com/a": (301, {"location": "https://evil.test/a"}, b""),
                  "https://developers.google.com/b": (301, {"location": "http://developers.google.com/b"}, b"")}
        with mock.patch.object(s, "DELAY", 0), mock.patch.object(sw, "RETRY_WAIT", 0), \
                mock.patch.object(s, "_one_request", fake_server(routes, calls)):
            ra = sw.check_one("https://developers.google.com/a", allowed={"developers.google.com"})
            rb = sw.check_one("https://developers.google.com/b", allowed={"developers.google.com"})
        self.assertEqual(calls, ["https://developers.google.com/a", "https://developers.google.com/b"])
        self.assertTrue(ra["out_of_scope"] and rb["out_of_scope"])

    def test_self_update_passes_the_official_hosts(self):
        text = (REPO / "shared" / "scripts" / "self_update.py").read_text(encoding="utf-8")
        self.assertIn("source_watch.check_one(u, allowed=allowed)", text)


class DnsInsideTheTimeLimit(unittest.TestCase):
    def test_slow_dns_stops_at_the_limit(self):
        def slow(*a, **k):
            time.sleep(3)
            return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 443))]
        with mock.patch.object(socket, "getaddrinfo", slow):
            t0 = time.time()
            with self.assertRaises(TimeoutError):
                s.resolve_public("https://e.test/", timeout=0.3)
            self.assertLess(time.time() - t0, 2)

    def test_security_text_says_what_the_limit_covers(self):
        self.assertIn("from the start of the DNS lookup through every connection attempt", (REPO / "SECURITY.md").read_text(encoding="utf-8"))


class YoutubeSavedInput(unittest.TestCase):
    def run_module(self, payload):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "api.json"
            f.write_text(payload, encoding="utf-8")
            out = pathlib.Path(d) / "yt.json"
            p = subprocess.run([sys.executable, str(REPO / "shared" / "scripts" / "video_platform_check.py"),
                                "--api-json", str(f), "--out", str(out)], capture_output=True, text=True)
            return p, (json.loads(out.read_text(encoding="utf-8")) if out.exists() else None)

    def test_not_json_or_wrong_shape_stops_cleanly(self):
        for payload in ("not json", "[1, 2]", '"text"', '{"items": "x"}'):
            p, _ = self.run_module(payload)
            self.assertNotEqual(p.returncode, 0, payload)
            self.assertNotIn("Traceback", p.stderr, payload)
            self.assertIn("Stopped", p.stderr, payload)

    def test_odd_items_are_reported_not_checked(self):
        p, rep = self.run_module('{"items": [1, "x", {"kind": "youtube#video", "snippet": "bad"}]}')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(len(rep["invalid_items"]), 3)
        self.assertEqual(rep["videos"], [])


class DocumentsMatchTheCode(unittest.TestCase):
    def test_no_audit_workflow_promise(self):
        for rel in ("shared/policies/YOUTUBE-API-NOTICE.md", "shared/policies/PRIVACY-DPDP.md"):
            text = (REPO / rel).read_text(encoding="utf-8")
            self.assertNotIn("GitHub audit workflow", text)
            self.assertNotIn("Never keeps YouTube data beyond 30 days", text)

    def test_antigravity_workspace_folder(self):
        text = (REPO / "INSTALL-WITH-AI.md").read_text(encoding="utf-8")
        self.assertIn("| Antigravity | `gemini` | `~/.gemini/config/skills/` | `.agents/skills/` |", text)
        self.assertIn("verify → inspect → extract → check fingerprints → install", text)

    def test_licence_summary_names_tests_and_workflows(self):
        text = (REPO / "LICENSE.md").read_text(encoding="utf-8")
        self.assertIn("the tests in `tests/`", text)
        self.assertIn("the workflows in `.github/workflows/`", text)

    def test_readme_shows_tested_status_next_to_downloads(self):
        text = (REPO / "README.md").read_text(encoding="utf-8")
        i, j = text.index("gemini zip (latest release)"), text.index("**Tested status")
        self.assertLess(j - i, 400)


if __name__ == "__main__":
    unittest.main()
