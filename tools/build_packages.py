#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
"""Build and validate the Claude, ChatGPT, Gemini and Gemini app skills from ../shared into ../skills, and zip them into ../dist.

Usage: python -I tools/build_packages.py
"""
import hashlib, json, re, shutil, sys, zipfile
from pathlib import Path

import os
ROOT = Path(__file__).resolve().parent.parent
if os.name == "nt" and not str(ROOT).startswith("\\\\?\\"):
    ROOT = Path("\\\\?\\" + str(ROOT))  # allow paths longer than 260 characters on Windows
SHARED, OUT, ZIPS = ROOT / "shared", ROOT / "skills", ROOT / "dist"  # unpacked skills / release zips
NAME = "organic-visibility-audit-rudrabha-mukherjee"
VERSION = "1.11.11"

import importlib.util  # noqa: E402  one fingerprint rule, shared with the installed copy's check
_spec = importlib.util.spec_from_file_location("ova_fingerprint", SHARED / "scripts" / "self_update.py")
sys.path.insert(0, str(SHARED / "scripts"))
SELF_UPDATE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(SELF_UPDATE)
sys.path.pop(0)

NOTES = {
    "claude": """## Platform notes: Claude
- **Where it works:** Claude Code (`~/.claude/skills/` or `.claude/skills/`), Claude apps (upload the zip under Customize > Skills; code execution must be on), the Claude API with the code execution tool, and the Agent SDK.
- **Network:** Claude Code has network access, so use `--url`. In the API code sandbox there is no network: fetch the page with the web fetch tool, save it, then use `--html`. In Claude apps network access depends on settings; try `--url` first, then fall back to `--html`.
- **Browser (RENDER checks):** use a browser tool if one is connected; otherwise mark RENDER factors NOT-VERIFIABLE with the resolver.
- **Search (LIVE-SEARCH checks):** use the web search tool and record the query and date.""",
    "chatgpt": """## Platform notes: ChatGPT and Codex
- **Where it works:** ChatGPT accounts where skills are enabled (sidebar > Plugins > Skills > Add > Upload from your computer, then choose the zip; OpenAI's help page names Business, Enterprise, Healthcare and Edu, and the upload also worked on a personal paid account on 6 December 2026), the ChatGPT desktop app, Codex CLI and IDE (`.agents/skills/` in the repository or `~/.agents/skills/`), and the OpenAI API shell tool.
- **Invoke:** `@organic-visibility-audit-rudrabha-mukherjee` in ChatGPT, or `$organic-visibility-audit-rudrabha-mukherjee` or `/skills` in Codex. It starts only when you ask for it.
- **Network:** Codex usually has network access, so use `--url`. If the code sandbox has no network, read the page with web browsing, save the HTML and use `--html`.
- **Search (LIVE-SEARCH checks):** use web search and record the query and date.""",
    "gemini": """## Platform notes: Gemini
- **Gemini app:** use the separate **gemini-app** zip (the app refuses this full package). Customize > Skills > Create > Upload, choose that zip, wait for the files, then click Create to save (leaving the page discards it); or use it after Gems move to skills. Invoke with `/` (changing to `@`) and the skill name. Scripts in the Gemini app run **without internet access**, so ask the user for the saved page (File > Save page as, or view-source text) and run `--html`. Say clearly that HTTP status, robots.txt and sitemap checks need the CLI or a saved copy of those files.
- **Gemini CLI:** put the folder in `.gemini/skills/` or `.agents/skills/` (workspace) or `~/.gemini/skills/` (user). Approve activation when asked. The CLI has network access, so `--url` works.
- **Antigravity:** put the folder in `.agents/skills/` (workspace) or `~/.gemini/config/skills/` (user). Not tested by the author.
- **Search (LIVE-SEARCH checks):** use Google Search grounding where available and record the query and date.""",
}

OPENAI_YAML = """interface:
  display_name: "Organic Visibility Audit"
  short_description: "Website organic visibility audit (SEO, AEO, GEO): 433-factor catalogue, labelled vs verified coverage"
  default_prompt: "Run a full SEO audit of this URL with Rudrabha Mukherjee's Organic Visibility Audit:"
policy:
  allow_implicit_invocation: false   # start only when the user asks for it (audit findings AI-06, OPS-06)
"""

ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
GEMINI_OK = {".md", ".py", ".csv", ".json", ".yaml", ".yml", ".txt"}

# Gemini app edition (6 December 2026): the Gemini app refused to save the full package. Tests in the app showed that
# the scripts, the JSON files and the long licence and policy texts each made the save fail, while SKILL.md, the
# records, the reference notes, the CSV catalogues and NOTICE.md saved. The app also wants SKILL.md in the zip's main
# folder. This edition keeps only the files that saved, and points to the full policies.
GEMINI_APP_NOTES = """## Platform notes: Gemini app edition
- **This edition has no scripts.** The Gemini app does not accept them (they fetch web pages). Wherever these instructions say to run a script, do the same check by reading the page source, response headers or files that the user pastes or uploads, and say which checks could not be done. Report every such check as labelled, never as auto-checked or verified, unless you cite dated evidence.
- **Install:** Customize > Skills > Create > Upload, choose this zip, wait for the files, then click Create (leaving the page discards it). Invoke with `/` (changing to `@`) and the skill name.
- **Left out of this edition:** `scripts/`, `references/*.json` and the policies other than NOTICE.md. They still apply; read them in the full package or the public repository (see `policies/GEMINI-APP-EDITION.md`). The self-check of the files (Step 0) needs the full package; in the app, report it as not possible.
- **Full package:** use the `gemini` zip for the Gemini CLI and Antigravity, where scripts can run.
- **Search (LIVE-SEARCH checks):** use Google Search grounding where available and record the query and date."""

GEMINI_APP_README = """# Gemini app edition: what is left out

Conceived and created by Rudrabha Mukherjee. Copyright (c) 2026 Rudrabha Mukherjee.

The Gemini app refused to save the full package (tested 6 December 2026). This edition therefore leaves out:
- `scripts/` (the Gemini app does not accept scripts that fetch web pages),
- `references/*.json` (the source baseline and file fingerprints, used only by the scripts),
- the policy files other than NOTICE.md: licences, terms of use, privacy and DPDP, security, disclaimer, citation,
  YouTube API notice, maintenance and freshness.

Those policies still apply in full. Read them in the `policies/` folder of the full package or of the public
repository: https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee

Licences: documents and catalogues CC BY 4.0; code Apache-2.0 (full texts in the repository's LICENSES folder).
"""


def gemini_app_keep(rel):
    """Files kept in the Gemini app edition (rel is a POSIX path inside the package)."""
    if rel == "SKILL.md" or rel.startswith("records/"):
        return True
    if rel.startswith("references/"):
        return not rel.endswith(".json")
    return rel in ("policies/NOTICE.md", "policies/GEMINI-APP-EDITION.md")


def write_gemini_app_zip(zpath, pkg):
    """Same fixed bytes rule as write_zip, but SKILL.md sits in the zip's main folder, as the Gemini app asks."""
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(pkg.rglob("*"), key=lambda x: str(x.relative_to(pkg)).replace("\\", "/")):
            rel = p.relative_to(pkg).as_posix()
            if p.is_file() and gemini_app_keep(rel):
                info = zipfile.ZipInfo(rel, date_time=ZIP_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                info.create_system = 3
                z.writestr(info, p.read_bytes())


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert m, "missing front matter"
    keys = re.findall(r"^([A-Za-z-]+):", m.group(1), re.M)
    name = re.search(r"^name:\s*(.+)$", m.group(1), re.M).group(1).strip()
    desc = re.search(r"^description:\s*(.+)$", m.group(1), re.M).group(1).strip()
    return keys, name, desc


def validate(pkg, platform):
    errors = []
    text = (pkg / "SKILL.md").read_text(encoding="utf-8")
    keys, name, desc = frontmatter(text)
    if set(keys) - ALLOWED_KEYS:
        errors.append(f"unexpected front-matter keys {set(keys) - ALLOWED_KEYS}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("name must be lowercase letters, digits and single hyphens, max 64")
    if name != pkg.name:
        errors.append("name must match the folder name")
    if any(w in name for w in ("claude", "anthropic")):
        errors.append("name contains a reserved word")
    if not 1 <= len(desc) <= 1024 or "<" in desc or ">" in desc:
        errors.append(f"description length {len(desc)} or angle brackets")
    if not desc.startswith(('"', "'")) and (": " in desc or " #" in desc or desc[0] in "!&*[]{}|>%@`,?-"):
        errors.append("description is not valid plain YAML (': ', ' #' or a special first character); strict parsers reject it")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md over 500 lines")
    if "{{" in text:
        errors.append("unfilled template placeholder")
    for req in ("references/parameters.csv", "references/sources.csv", "references/methodology.md", "scripts/seo_scan.py",
                "scripts/coverage_check.py", "policies/NOTICE.md", "policies/LICENSE-CODE.md", "policies/LICENSE-DOCS.md",
                "policies/PRIVACY-DPDP.md", "records/CHANGELOG.md", "policies/YOUTUBE-API-NOTICE.md", "references/platforms/youtube-factors.csv", "scripts/video_platform_check.py", "scripts/source_watch.py", "references/sources-baseline.json", "scripts/self_update.py",
                "policies/MAINTENANCE-AND-FRESHNESS.md"):
        if not (pkg / req).exists():
            errors.append(f"missing {req}")
    if platform == "gemini":
        bad = [str(p.relative_to(pkg)) for p in pkg.rglob("*") if p.is_file() and p.suffix.lower() not in GEMINI_OK]
        if bad:
            errors.append(f"file types not accepted by the Gemini app: {bad}")
    size = sum(p.stat().st_size for p in pkg.rglob("*") if p.is_file())
    if size > 30 * 1024 * 1024:
        errors.append("package over 30 MB")
    for p in pkg.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".py", ".yaml") and "—" in p.read_text(encoding="utf-8"):
            errors.append(f"em dash found in {p.relative_to(pkg)} (house style)")
    return errors, size, len(desc)


def digest(folder):
    """Hash of the shared core, independent of OS line endings and file order."""
    h = hashlib.sha256()
    files = [p for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"]
    for p in sorted(files, key=lambda x: x.relative_to(folder).as_posix()):
        data = p.read_bytes()
        if p.suffix.lower() in TEXT_EXT:
            data = data.replace(b"\r\n", b"\n")
        h.update(p.relative_to(folder).as_posix().encode()); h.update(data)
    return h.hexdigest()[:16]


TEXT_EXT = {".md", ".py", ".csv", ".json", ".yaml", ".yml", ".txt"}
ZIP_TIME = (2026, 1, 1, 0, 0, 0)   # fixed, so the same source always gives the same zip bytes


def write_text_lf(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:   # Python 3.8 compatible
        f.write(text)


def copy_tree_lf(src, dst):
    """Copy shared/ to the package. Refuses symbolic links; text files get LF line endings on every OS."""
    problems = []
    for dirpath, dirnames, filenames in os.walk(src):
        dirnames[:] = sorted(d for d in dirnames if d not in ("__pycache__", "local"))   # local/ belongs to an installed copy
        for d in dirnames:
            if os.path.islink(os.path.join(dirpath, d)):
                problems.append(f"symbolic link not allowed: {os.path.join(dirpath, d)}")
        rel = os.path.relpath(dirpath, src)
        os.makedirs(os.path.join(dst, rel), exist_ok=True)
        for name in sorted(filenames):
            s = os.path.join(dirpath, name)
            if name.endswith(".pyc"):
                continue
            if os.path.islink(s):
                problems.append(f"symbolic link not allowed: {s}")
                continue
            data = open(s, "rb").read()
            if os.path.splitext(name)[1].lower() in TEXT_EXT:
                data = data.replace(b"\r\n", b"\n")
            with open(os.path.join(dst, rel, name), "wb") as f:
                f.write(data)
    return problems


def write_fingerprints(pkg):
    """Ship the core-file fingerprints inside the package, so an installed copy can detect changed files and a version
    bump can never re-record them silently (audit findings AI-03, REP-01). Same file set and hashing as self_update.py."""
    files = [pkg / "SKILL.md"]
    for sub in ("scripts", "policies", "references", "agents", "records"):
        if (pkg / sub).exists():
            files += [p for p in (pkg / sub).rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"]
    target = pkg / "references" / "core-fingerprints.json"
    data = {"version": VERSION, "files": {
        p.relative_to(pkg).as_posix(): hashlib.sha256(SELF_UPDATE.fingerprint_bytes(p, p.relative_to(pkg).as_posix())).hexdigest()
        for p in sorted(files) if p != target}}
    write_text_lf(target, json.dumps(data, indent=1, sort_keys=True) + "\n")


def write_zip(zpath, pkg):
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(pkg.rglob("*"), key=lambda x: str(x.relative_to(pkg)).replace("\\", "/")):
            if p.is_file():
                info = zipfile.ZipInfo((Path(NAME) / p.relative_to(pkg)).as_posix(), date_time=ZIP_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                info.create_system = 3
                z.writestr(info, p.read_bytes())


def main():
    template = (ROOT / "tools" / "SKILL.template.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    stage = ROOT / ".build-stage"
    if stage.exists():
        shutil.rmtree(stage)
    s_out, s_zips = stage / "skills", stage / "dist"
    s_zips.mkdir(parents=True)
    ok = True
    shared_hash = digest(SHARED)
    for platform, notes in NOTES.items():
        pkg = s_out / platform / NAME
        link_problems = copy_tree_lf(SHARED, pkg)
        write_text_lf(pkg / "SKILL.md", template.replace("{{PLATFORM_NOTES}}", notes))
        if platform == "chatgpt":
            (pkg / "agents").mkdir()
            write_text_lf(pkg / "agents" / "openai.yaml", OPENAI_YAML)
        write_fingerprints(pkg)
        errors, size, dlen = validate(pkg, platform)
        errors = link_problems + errors
        zpath = s_zips / f"{NAME}-{platform}-v{VERSION}.zip"
        write_zip(zpath, pkg)
        print(f"{platform:8s} files={sum(1 for p in pkg.rglob('*') if p.is_file())} bytes={size} desc={dlen} "
              f"zip={zpath.name} sha256={hashlib.sha256(zpath.read_bytes()).hexdigest()[:16]} errors={errors or 'none'}")
        ok &= not errors
    # Gemini app edition, derived from the same shared core (see GEMINI_APP_NOTES)
    pkg = s_out / "gemini-app" / NAME
    link_problems = copy_tree_lf(SHARED, pkg)
    write_text_lf(pkg / "SKILL.md", template.replace("{{PLATFORM_NOTES}}", GEMINI_APP_NOTES))
    write_text_lf(pkg / "policies" / "GEMINI-APP-EDITION.md", GEMINI_APP_README)
    for p in sorted(pkg.rglob("*"), reverse=True):
        if p.is_file() and not gemini_app_keep(p.relative_to(pkg).as_posix()):
            p.unlink()
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    errors = link_problems + [e for e in validate(pkg, "gemini")[0] if not e.startswith("missing ")]
    if any(p.suffix.lower() in (".py", ".json") for p in pkg.rglob("*") if p.is_file()):
        errors.append("gemini-app edition must not contain scripts or JSON files")
    zpath = s_zips / f"{NAME}-gemini-app-v{VERSION}.zip"
    write_gemini_app_zip(zpath, pkg)
    print(f"{'gemini-app':8s} files={sum(1 for p in pkg.rglob('*') if p.is_file())} "
          f"zip={zpath.name} sha256={hashlib.sha256(zpath.read_bytes()).hexdigest()[:16]} errors={errors or 'none'}")
    ok &= not errors
    print("shared core hash:", shared_hash)
    if not ok:
        shutil.rmtree(stage)
        print("Validation failed: skills/ and dist/ were left unchanged.")
        sys.exit(1)
    for final, staged in ((OUT, s_out), (ZIPS, s_zips)):   # promote only after every package passed
        if final.exists():
            shutil.rmtree(final)
        shutil.move(str(staged), str(final))
    shutil.rmtree(stage)
    sys.exit(0)


if __name__ == "__main__":
    main()
