#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
# Part of "Rudrabha Mukherjee's Organic Visibility Audit". See ../policies/NOTICE.md and ../policies/LICENSE-CODE.md.
"""Plan an audit and prove its coverage (the blind-spot identifier).

1) plan    : which parameters can run with the tools you have, and in what cheap-first order.
   python coverage_check.py plan --have network,browser,search [--scope page|site|full]
2) verify  : merge scanner results and model findings. Reports three numbers: LABELLED (every factor has a valid
   status), AUTO-CHECKED (PASS/WARN/FAIL from the scanner's heuristics) and VERIFIED (PASS/WARN/FAIL backed by cited,
   dated evidence). VERIFIED is split into OFFICIAL (cites a page on references/official-hosts.txt) and OBSERVED
   (cites any other address, usually the audited site). Invalid entries are rejected as quality problems.
   python coverage_check.py verify --scan scan.json --findings findings.json [--plan plan.json] [--out coverage.json]
                                   [--require-complete]
   Exit codes: 0 fine, 2 quality problems, 3 unassessed factors with --require-complete.

findings.json is a list of objects: {"id": "F061", "status": "PASS|WARN|FAIL|INFO|NOT-VERIFIABLE|NOT-APPLICABLE",
"evidence_class": "Observed", "evidence": "...", "confidence": "high|medium|low", "note": "..."}.
PASS, WARN and FAIL need an allowed evidence_class, an allowed confidence and evidence that names its source:
  * a scanner result that exists in scan.json with the same status, written "scan:F061=PASS" (counted as auto-checked), or
  * an https address plus the date it was read (YYYY-MM-DD), or
  * "file:<name>" (saved page, screenshot, owner export) plus the date (YYYY-MM-DD).
INFO, NOT-VERIFIABLE and NOT-APPLICABLE need a real reason (evidence or note of at least 10 characters).
With --plan, PASS/WARN/FAIL for a method that the plan marked as blocked (tool not available) are rejected.
Standard library only; no network use.
"""
import argparse, csv, json, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
PARAMS = os.path.join(HERE, "..", "references", "parameters.csv")
NEEDS = {"SCRIPT-HTML": {"html"}, "SCRIPT-HTTP": {"network"}, "SCRIPT-CRAWL": {"network"}, "RENDER": {"browser"},
         "FIELD-DATA": {"network"}, "MODEL-REVIEW": {"html"}, "LIVE-SEARCH": {"search"}, "OWNER-DATA": {"owner-data"},
         "REFERENCE": set()}
ORDER = ["REFERENCE", "SCRIPT-HTML", "SCRIPT-HTTP", "SCRIPT-CRAWL", "MODEL-REVIEW", "FIELD-DATA", "RENDER",
         "LIVE-SEARCH", "OWNER-DATA"]
FINAL = {"PASS", "WARN", "FAIL", "INFO", "NOT-VERIFIABLE", "NOT-APPLICABLE"}
EVIDENCE_CLASSES = {"verified", "observed", "derived", "estimated", "inferred"} | {m.lower() for m in NEEDS}
CONFIDENCE = {"high", "medium", "moderate", "low"}
MIN_EVIDENCE = 20
MIN_REASON = 10
SCAN_REF = re.compile(r"\bscan(?:\.json)?\s*[:#]\s*([A-Z]{1,2}\d{3})\s*[=:]\s*(PASS|WARN|FAIL|INFO|NOT-VERIFIABLE|NOT-APPLICABLE)\b")
HTTPS_REF = re.compile(r"https://[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
FILE_REF = re.compile(r"\bfile:\s*[^\s,;]+\.[A-Za-z0-9]{1,5}\b")
DATE_REF = re.compile(r"\b20\d{2}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b")
HOSTS = os.path.join(HERE, "..", "references", "official-hosts.txt")
HTTPS_HOST = re.compile(r"https://([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def official_hosts():
    """Hosts of first-party documentation (references/official-hosts.txt). Empty if the file is missing."""
    try:
        with open(HOSTS, encoding="utf-8") as f:
            return {l.strip().lower() for l in f if l.strip() and not l.lstrip().startswith("#")}
    except OSError:
        return set()


def cites_official(evidence, hosts):
    """True if the evidence cites an https address on an official host or one of its subdomains."""
    for h in HTTPS_HOST.findall(evidence):
        h = h.lower().rstrip(".")
        h = h[4:] if h.startswith("www.") else h
        if any(h == o or h.endswith("." + o) for o in hosts):
            return True
    return False


def evidence_kind(evidence, scan_status):
    """Return ('cited' or 'scanner', None) when the evidence names a real source, or (None, problem)."""
    if len(evidence) < MIN_EVIDENCE or not re.search(r"[A-Za-z]{3}", evidence):
        return None, f"evidence too short or not descriptive (at least {MIN_EVIDENCE} characters)"
    dated = bool(DATE_REF.search(evidence))
    if (HTTPS_REF.search(evidence) or FILE_REF.search(evidence)) and dated:
        return "cited", None
    refs = SCAN_REF.findall(evidence)
    if refs:
        bad = [f"{i}={st}" for i, st in refs if scan_status.get(i) != st]
        if bad:
            return None, f"scanner reference(s) {bad} do not match scan.json"
        return "scanner", None
    return None, ("evidence names no checkable source: give scan:<ID>=<STATUS> from scan.json, or an https address "
                  "plus the read date (YYYY-MM-DD), or file:<name> plus the date")


def load_params():
    with open(PARAMS, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def plan(args):
    have = {h.strip() for h in args.have.split(",") if h.strip()} | {"html"}
    rows = [r for r in load_params() if r["level"] == "factor"]
    if args.scope == "page":
        rows = [r for r in rows if "page" in r["layer"].split("+")]
    elif args.scope == "site":
        rows = [r for r in rows if "site" in r["layer"].split("+") or "page" in r["layer"].split("+")]   # no off-site factors
    by = defaultdict(list)
    for r in rows:
        ok = NEEDS[r["check_method"]] <= have
        by[(ORDER.index(r["check_method"]), r["check_method"], ok)].append(r["id"])
    out = {"tools_available": sorted(have), "scope": args.scope, "steps": [], "blocked": []}
    for (_order, m, ok), ids in sorted(by.items()):
        entry = {"method": m, "count": len(ids), "token_cost_tier": next(r["token_cost_tier"] for r in rows if r["check_method"] == m),
                 "ids": ids}
        (out["steps"] if ok else out["blocked"]).append(entry)
    out["runnable"] = sum(s["count"] for s in out["steps"])
    out["blocked_count"] = sum(s["count"] for s in out["blocked"])
    s = json.dumps(out, indent=1)
    if args.out:
        open(args.out, "w", encoding="utf-8").write(s)
    print(json.dumps({k: out[k] for k in ("tools_available", "runnable", "blocked_count")}) if args.out else s)


VERDICTS = {"PASS", "WARN", "FAIL"}


def verify(args):
    """Separate numbers:
    labelled     = the factor has a valid final status (any of FINAL);
    auto_checked = PASS, WARN or FAIL from the scanner's heuristics (or a model finding that only cites scan.json);
    verified     = PASS, WARN or FAIL from a model finding with an allowed evidence class and confidence, and evidence
                   that cites an https address or a file plus the date.
    INFO, NOT-VERIFIABLE and NOT-APPLICABLE are labelled, never verified, and need a real reason. Invalid entries are
    quality problems and count as unassessed. Exit code 2 when there are quality problems (3 with --require-complete
    and gaps)."""
    params = load_params()
    hosts = official_hosts()
    factors = {r["id"]: r for r in params if r["level"] == "factor"}
    got, bad, scan_status = {}, [], {}
    if args.scan:
        for r in json.load(open(args.scan, encoding="utf-8-sig")).get("results", []):
            fid, st = r.get("id"), r.get("status")
            if fid not in factors:
                continue
            if st not in FINAL:
                bad.append({"id": fid, "problem": f"scanner status '{st}' is not a valid final status"})
                continue
            scan_status.setdefault(fid, st)
            got.setdefault(fid, {"status": st, "source": "scanner", "verified": False, "auto": st in VERDICTS})
    blocked = set()
    if getattr(args, "plan", None):
        plan_data = json.load(open(args.plan, encoding="utf-8-sig"))
        blocked = {x.get("method") for x in plan_data.get("blocked", []) if isinstance(x, dict)}
    if args.findings:
        for r in json.load(open(args.findings, encoding="utf-8-sig")):
            if not isinstance(r, dict):
                bad.append({"id": None, "problem": "finding is not an object"})
                continue
            fid, st = r.get("id"), r.get("status")
            if fid not in factors:
                bad.append({"id": fid, "problem": "unknown factor id"})
                continue
            if st not in FINAL:
                bad.append({"id": fid, "problem": f"status '{st}' is not a valid final status"})
                continue
            evidence = " ".join(str(r.get("evidence") or "").split())
            note = " ".join(str(r.get("note") or "").split())
            problems, kind = [], None
            if st in VERDICTS:
                ec = str(r.get("evidence_class") or "").strip().lower()
                if not ec:
                    problems.append("no evidence_class")
                elif ec not in EVIDENCE_CLASSES:
                    problems.append(f"evidence_class '{r.get('evidence_class')}' is not allowed")
                conf = str(r.get("confidence") or "").strip().lower()
                if not conf:
                    problems.append("no confidence level")
                elif conf not in CONFIDENCE:
                    problems.append(f"confidence '{r.get('confidence')}' is not allowed (high, medium, low)")
                if not evidence:
                    problems.append("no evidence")
                else:
                    kind, why = evidence_kind(evidence, scan_status)
                    if why:
                        problems.append(why)
                method = factors[fid]["check_method"]
                if method in blocked:
                    problems.append(f"the plan marked {method} as blocked (tool not available), so {st} cannot be verified")
            else:
                reason = evidence or note
                if len(reason) < MIN_REASON or not re.search(r"[A-Za-z]{3}", reason):
                    problems.append(f"no real reason given (evidence or note of at least {MIN_REASON} characters)")
            if problems:
                bad.append({"id": fid, "problem": "model finding rejected: " + ", ".join(problems)})
                continue
            prev = got.get(fid)
            # Model findings may refine scanner INFO, never silently overwrite a scanner FAIL/WARN.
            if not prev or prev["status"] in ("INFO", "NOT-VERIFIABLE") or st in ("FAIL", "WARN"):
                got[fid] = {"status": st, "source": "model", "verified": kind == "cited", "auto": kind == "scanner",
                            "official": kind == "cited" and cites_official(evidence, hosts),
                            "confidence": r.get("confidence"), "evidence_class": r.get("evidence_class")}
    missing, unverifiable = [], []
    for fid, p in factors.items():
        g = got.get(fid)
        if not g:
            missing.append({"id": fid, "parameter": p["parameter"], "method": p["check_method"], "resolver": p["fallback"]})
        elif g["status"] == "NOT-VERIFIABLE":
            unverifiable.append({"id": fid, "parameter": p["parameter"], "method": p["check_method"], "resolver": p["fallback"]})
    statuses = Counter(g["status"] for fid, g in got.items() if fid in factors)
    verified = sum(1 for g in got.values() if g["verified"])
    auto = sum(1 for g in got.values() if g.get("auto") and not g["verified"])
    official = sum(1 for g in got.values() if g.get("official"))
    n = len(factors)
    report = {
        "factors_total": n,
        "factors_labelled": sum(statuses.values()),
        "factors_verified": verified,
        "factors_verified_official": official,
        "factors_verified_observed": verified - official,
        "labelled_percent": round(100 * (n - len(missing)) / n, 1),
        "verified_percent": round(100 * verified / n, 1),
        "factors_auto_checked": auto,
        "auto_checked_percent": round(100 * auto / n, 1),
        "plan_used": bool(getattr(args, "plan", None)),
        "status_counts": dict(statuses),
        "blind_spots_unassessed": missing,
        "blind_spots_not_verifiable": unverifiable,
        "quality_problems": bad,
        "rule": "'Labelled' only means every factor has a status. 'Auto-checked' factors come from the scanner's "
                "heuristics and must be reported separately. Only 'verified' factors have cited, dated evidence. "
                "Report 'verified' in two parts: 'official' cites a page on references/official-hosts.txt; "
                "'observed' cites any other address (usually the audited site itself), so it shows what was seen, "
                "not that an official guideline was checked. This script checks only the form of the evidence (address, host and "
                "date): it does not open the page or check that the page supports the finding. "
                "The report may not say 'complete' while blind_spots_unassessed is non-empty, and must show both numbers. "
                "Every NOT-VERIFIABLE item must appear in the report's limitations with its resolver.",
    }
    # older names kept for compatibility; they mean 'labelled', not 'verified'
    report["factors_with_status"], report["coverage_percent"] = report["factors_labelled"], report["labelled_percent"]
    s = json.dumps(report, indent=1, ensure_ascii=False)
    if args.out:
        open(args.out, "w", encoding="utf-8").write(s)
    print(json.dumps({k: report[k] for k in ("factors_total", "factors_labelled", "factors_auto_checked", "factors_verified",
                                             "factors_verified_official", "factors_verified_observed",
                                             "labelled_percent", "auto_checked_percent", "verified_percent",
                                             "status_counts")}, indent=1))
    print(f"unassessed: {len(missing)}  not verifiable: {len(unverifiable)}  quality problems: {len(bad)}")
    if bad:
        sys.exit(2)
    if getattr(args, "require_complete", False) and missing:
        sys.exit(3)


def show(args):
    """Print only the factor rows asked for, so the AI does not read the whole parameters.csv."""
    ids = {i.strip().upper() for i in (args.ids or "").split(",") if i.strip()}
    rows = [r for r in load_params() if r["level"] == "factor"]
    if ids:
        rows = [r for r in rows if r["id"].upper() in ids]
    if args.method:
        rows = [r for r in rows if r["check_method"].upper() == args.method.upper()]
    if args.category:
        rows = [r for r in rows if r["category"].lower().startswith(args.category.lower())]
    if args.list_categories:
        cats = {}
        for r in rows:
            cats[r["category"]] = cats.get(r["category"], 0) + 1
        for c in sorted(cats):
            print(f"{c} ({cats[c]})")
        return
    if not (ids or args.method or args.category):
        print("Give --ids, --method or --category (or --list-categories). Printing all 433 factors is what this command avoids.")
        sys.exit(2)
    for r in rows:
        print(f"{r['id']} | {r['parameter']} | {r['category']} | {r['check_method']} | myth guard: {r['myth_guard'] or '-'} | fallback: {r['fallback'] or '-'} | sources: {r['source_refs'] or '-'}")
    print(f"{len(rows)} factor(s)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("plan"); p1.add_argument("--have", default=""); p1.add_argument("--scope", default="full", choices=["page", "site", "full"]); p1.add_argument("--out")
    p2 = sub.add_parser("verify"); p2.add_argument("--scan"); p2.add_argument("--findings"); p2.add_argument("--out"); p2.add_argument("--plan", help="plan.json from 'plan'; verdicts for blocked methods are rejected"); p2.add_argument("--require-complete", action="store_true", help="exit 3 if any factor is unassessed")
    p3 = sub.add_parser("show", help="print only the factor rows you need (by id, check method or category)")
    p3.add_argument("--ids", help="comma list, for example F039,F162"); p3.add_argument("--method", help="check method, for example MODEL-REVIEW")
    p3.add_argument("--category", help="category or its start, for example C04"); p3.add_argument("--list-categories", action="store_true")
    a = ap.parse_args()
    {"plan": plan, "verify": verify, "show": show}[a.cmd](a)


if __name__ == "__main__":
    main()
