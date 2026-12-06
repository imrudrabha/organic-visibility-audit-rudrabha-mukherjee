# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Regression tests for version 1.11.3 (5 December 2026): exact-origin scope, one monotonic time budget,
malformed start addresses and validated saved YouTube input. No network access; synthetic data only.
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

import seo_scan as s   # noqa: E402

HTML = b"<html><head><title>T</title></head><body>x</body></html>"


def fake_server(routes, calls):
    def one(url, method, max_bytes):
        calls.append(url)
        st, hd, body = routes.get(url, (404, {"content-type": "text/html"}, b"missing"))
        return st, hd, body, False, None, 1, 1
    return one


class ExactOrigin(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.delay = mock.patch.object(s, "DELAY", 0)
        self.delay.start()

    def tearDown(self):
        self.delay.stop()

    def test_origin_of(self):
        self.assertEqual(s.origin_of("https://E.test/a"), ("https", "e.test", 443))
        self.assertEqual(s.origin_of("http://e.test:8080/"), ("http", "e.test", 8080))
        for bad in ("http://[::1", "ftp://e.test/", "", "http:///x", "http://e.test:99999/", None):
            self.assertIsNone(s.origin_of(bad), bad)

    def test_crawl_never_contacts_the_www_or_http_twin(self):
        g, _ = s.parse_robots("User-agent: *\nAllow: /\n")
        routes = {"https://e.test/a": (301, {"location": "http://e.test/a"}, b""),
                  "https://e.test/b": (200, {"content-type": "text/html"}, HTML)}
        with mock.patch.object(s, "_one_request", fake_server(routes, self.calls)):
            out = s.crawl("https://e.test/", ["https://www.e.test/x", "https://e.test/a", "https://e.test/b"], 10, g, "ok")
        self.assertEqual(self.calls, ["https://e.test/a", "https://e.test/b"])
        self.assertIn("another origin", json.dumps(out))

    def test_site_probes_stay_on_the_exact_origin(self):
        robots = b"User-agent: *\nAllow: /\nSitemap: https://www.e.test/sitemap.xml\n"
        routes = {"https://e.test/robots.txt": (200, {"content-type": "text/plain"}, robots),
                  "https://e.test/llms.txt": (302, {"location": "https://cdn.other.test/llms.txt"}, b"")}
        with mock.patch.object(s, "_one_request", fake_server(routes, self.calls)):
            res, _ = s.analyse_site("https://e.test", "/")
        contacted = {s.origin_of(c) for c in self.calls}
        allowed = {("https", "e.test", 443), ("http", "e.test", 80), ("https", "www.e.test", 443), ("http", "www.e.test", 80)}
        self.assertTrue(contacted <= allowed, contacted)
        self.assertNotIn("https://www.e.test/sitemap.xml", self.calls, "sitemap on another origin was fetched")
        self.assertFalse([c for c in self.calls if "other.test" in c])
        f107 = [r for r in res if r["id"] == "F107"][0]
        self.assertEqual(f107["status"], "NOT-VERIFIABLE")

    def test_host_variant_check_is_the_only_exception(self):
        text = (REPO / "shared" / "policies" / "SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("exact origin", text)
        self.assertIn("host-variant check", text)


class OneMonotonicBudget(unittest.TestCase):
    def test_several_slow_addresses_cannot_pass_the_deadline(self):
        attempts = []
        class SlowSocket:
            def __init__(self, *a, **k):
                self.t = None
            def settimeout(self, t):
                self.t = t
            def connect(self, sockaddr):
                attempts.append(self.t)
                time.sleep(min(self.t, 2))
                raise socket.timeout("timed out")
            def close(self):
                pass
        addrs = [(socket.AF_INET, ("93.184.215.14", 443)), (socket.AF_INET, ("93.184.215.15", 443)),
                 (socket.AF_INET, ("93.184.215.16", 443))]
        with mock.patch.object(s.socket, "socket", SlowSocket):
            t0 = time.monotonic()
            with self.assertRaises(OSError):
                s._connect_pinned(addrs, 15, time.monotonic() + 0.6)
            took = time.monotonic() - t0
        self.assertLess(took, 1.5)
        self.assertLessEqual(attempts[0], 0.61)

    def test_deadlines_use_the_monotonic_clock(self):
        src = (REPO / "shared" / "scripts" / "seo_scan.py").read_text(encoding="utf-8")
        self.assertNotIn("deadline - time.time()", src)
        self.assertIn("deadline = t0 + TOTAL_TIMEOUT", src)
        self.assertIn("t0 = time.monotonic()", src)


class MalformedStartAddress(unittest.TestCase):
    def test_refused_through_the_normal_path(self):
        calls = []
        for bad in ("http://[::1", "ftp://e.test/", "http://e.test:99999/", "http:///nohost", "not a url"):
            with tempfile.TemporaryDirectory() as d:
                out = pathlib.Path(d) / "o.json"
                with mock.patch.object(s, "_one_request", fake_server({}, calls)), \
                        mock.patch.object(sys, "argv", ["seo_scan.py", "--url", bad, "--out", str(out)]):
                    s.main()
                rep = json.loads(out.read_text(encoding="utf-8"))
            self.assertTrue(any("Refused for safety" in x for x in rep["limitations"]), (bad, rep["limitations"]))
        self.assertEqual(calls, [], "a malformed address reached the network layer")


class SavedYoutubeInput(unittest.TestCase):
    def run_module(self, payload):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "api.json"
            f.write_text(payload if isinstance(payload, str) else json.dumps(payload), encoding="utf-8")
            out = pathlib.Path(d) / "yt.json"
            p = subprocess.run([sys.executable, "-I", str(REPO / "shared" / "scripts" / "video_platform_check.py"),
                                "--api-json", str(f), "--out", str(out)], capture_output=True, text=True)
            return p, (json.loads(out.read_text(encoding="utf-8")) if out.exists() else None)

    def test_missing_items_field_stops(self):
        p, _ = self.run_module({"kind": "youtube#videoListResponse"})
        self.assertNotEqual(p.returncode, 0)
        self.assertIn('"items" field', p.stderr)
        self.assertNotIn("Traceback", p.stderr)

    def test_empty_list_is_an_empty_result_not_an_error(self):
        p, rep = self.run_module({"items": []})
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("empty result", rep["empty_result"])
        self.assertEqual(rep["videos"], [])

    def test_only_identified_supported_items_get_findings(self):
        items = [{"kind": "youtube#playlist", "id": "PLxxxxxxxxxxxxxxxx", "snippet": {}},
                 {"kind": "youtube#video", "id": "short", "snippet": {}},
                 {"kind": "youtube#video", "snippet": {"title": "no id"}},
                 {"kind": "youtube#channel", "id": "UC" + "a" * 22},
                 {"kind": "youtube#video", "id": "abcdefghijk", "snippet": {"title": "ok"}, "status": "bad"}]
        p, rep = self.run_module({"items": items})
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual([x["index"] for x in rep["invalid_items"]], [0, 1, 2, 3, 4])
        self.assertEqual(rep["videos"], [])
        self.assertIsNone(rep["channel"])

    def test_real_sample_still_works(self):
        sample = (REPO / "tests" / "youtube-sample-response.json").read_text(encoding="utf-8")
        p, rep = self.run_module(sample)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertNotIn("invalid_items", rep)
        self.assertTrue(rep["videos"] or rep["channel"])


if __name__ == "__main__":
    unittest.main()
