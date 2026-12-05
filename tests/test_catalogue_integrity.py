# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Integrity of the catalogues that the scripts read (parameters.csv, sources.csv, official-hosts.txt). No network."""
import csv, json, subprocess, sys, tempfile, unittest, urllib.parse
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REF = REPO / "shared" / "references"
METHODS = {"FIELD-DATA", "LIVE-SEARCH", "MODEL-REVIEW", "OWNER-DATA", "REFERENCE", "RENDER", "SCRIPT-CRAWL", "SCRIPT-HTML", "SCRIPT-HTTP"}


def rows(name):
    with open(REF / name, encoding="utf-8", newline="") as f:
        return list(csv.reader(f))


class Catalogue(unittest.TestCase):
    def test_parameters_rows_are_well_formed(self):
        r = rows("parameters.csv")
        head = r[0]
        self.assertEqual(len(r) - 1, 474)
        self.assertEqual([x[0] for x in r[1:] if len(x) != len(head)], [])     # a stray comma shifts the columns
        cm, refs = head.index("check_method"), head.index("source_refs")
        self.assertEqual({x[cm] for x in r[1:]} - METHODS, set())
        source_ids = {x[0] for x in rows("sources.csv")[1:]}
        for x in r[1:]:
            for ref in filter(None, (s.strip() for s in x[refs].replace(";", ",").split(","))):
                self.assertIn(ref, source_ids, f"{x[0]} cites unknown source {ref}")

    def test_sources_rows_and_official_hosts_agree(self):
        r = rows("sources.csv")
        head = r[0]
        self.assertEqual([x[0] for x in r[1:] if len(x) != len(head)], [])
        auth = head.index("authority")
        hosts = {line.strip().lower().removeprefix("www.") for line in (REF / "official-hosts.txt").read_text(encoding="utf-8").splitlines()
                 if line.strip() and not line.startswith("#")}
        for x in r[1:]:
            host = (urllib.parse.urlsplit(x[head.index("url")]).hostname or "").lower().removeprefix("www.")
            if not host:
                continue
            if x[auth] in ("official", "standard"):
                self.assertIn(host, hosts, f"source {x[0]} is {x[auth]} but its host is not in official-hosts.txt")
            else:
                self.assertNotIn(host, hosts, f"source {x[0]} is {x[auth]} but its host is in official-hosts.txt")

    def test_audit_workflow_steps_run_offline(self):
        """The same three commands as .github/workflows/audit.yml, on a saved page: all must exit 0."""
        scripts = REPO / "shared" / "scripts"
        with tempfile.TemporaryDirectory() as d:
            for args in (["seo_scan.py", "--html", str(REPO / "tests" / "structured-data-microdata.html"), "--base-url", "https://example.com/",
                          "--out", f"{d}/scan.json"],
                         ["coverage_check.py", "plan", "--have", "network", "--out", f"{d}/plan.json"],
                         ["coverage_check.py", "verify", "--scan", f"{d}/scan.json", "--out", f"{d}/coverage.json"]):
                r = subprocess.run([sys.executable, "-I", str(scripts / args[0])] + args[1:], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, args[0] + " " + r.stderr[-500:])
            cov = json.loads(Path(d, "coverage.json").read_text(encoding="utf-8"))
            self.assertEqual(cov["factors_verified"], 0)       # a scan alone never makes anything 'verified'


if __name__ == "__main__":
    unittest.main()
