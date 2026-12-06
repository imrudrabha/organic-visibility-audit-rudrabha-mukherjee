# SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee
# SPDX-License-Identifier: Apache-2.0
"""Build assets/walkthrough.gif: a silent, step-by-step mock-up of one real session.

Conceived and created by Rudrabha Mukherjee. Copyright (c) 2026 Rudrabha Mukherjee.

Every number and output line below was copied from a real run of package 1.11.10
on 6 December 2026 against https://example.com (a domain reserved for examples).
Home folders are written as "~". The chat panel is a mock-up of how an AI tool
replies; its words are illustrative.

Usage:  python tools/make_walkthrough_gif.py [--out assets/walkthrough.gif]
Needs:  Pillow. Uses Consolas and Georgia when present, else DejaVu fonts.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 960, 540
BG = (250, 248, 243)       # paper
INK = (28, 28, 30)
MUTED = (105, 105, 110)
RULE = (200, 196, 188)
ACCENT = (122, 30, 38)     # deep red
TERM_BG = (24, 26, 30)
TERM_FG = (225, 227, 230)
TERM_DIM = (140, 146, 156)
TERM_OK = (126, 196, 140)
TERM_WARN = (230, 190, 110)

REPO = "imrudrabha/organic-visibility-audit-rudrabha-mukherjee"
PKG = "organic-visibility-audit-rudrabha-mukherjee"
ZIP = f"{PKG}-claude-v1.11.10.zip"


def font(names: list[str], size: int) -> ImageFont.FreeTypeFont:
    for n in names:
        for base in ("C:/Windows/Fonts/", "/usr/share/fonts/truetype/dejavu/", ""):
            try:
                return ImageFont.truetype(base + n, size)
            except OSError:
                continue
    return ImageFont.load_default()


MONO = font(["consola.ttf", "DejaVuSansMono.ttf"], 15)
SERIF = font(["georgia.ttf", "DejaVuSerif.ttf"], 20)
SERIF_B = font(["georgiab.ttf", "DejaVuSerif-Bold.ttf"], 30)
SERIF_S = font(["georgia.ttf", "DejaVuSerif.ttf"], 15)
SANS = font(["segoeui.ttf", "DejaVuSans.ttf"], 16)
SANS_B = font(["segoeuib.ttf", "DejaVuSans-Bold.ttf"], 16)


def page(step: str, title: str, caption: str) -> Image.Image:
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((40, 24), step.upper(), font=SANS_B, fill=ACCENT)
    d.text((40, 46), title, font=SERIF, fill=INK)
    d.line((40, 80, W - 40, 80), fill=RULE, width=1)
    d.line((40, H - 62, W - 40, H - 62), fill=RULE, width=1)
    d.text((40, H - 50), caption, font=SANS, fill=MUTED)
    d.text((W - 40, H - 50), "Mock-up of a real session", font=SANS, fill=MUTED, anchor="ra")
    return im


def terminal(im: Image.Image, lines: list[tuple[str, tuple[int, int, int]]], top: int = 100) -> None:
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, top, W - 40, H - 80), radius=8, fill=TERM_BG)
    y = top + 18
    for text, colour in lines:
        d.text((60, y), text, font=MONO, fill=colour)
        y += 22


def cmd(text: str) -> tuple[str, tuple[int, int, int]]:
    return ("$ " + text, TERM_FG)


def out(text: str, colour=TERM_DIM) -> tuple[str, tuple[int, int, int]]:
    return (text, colour)


def reveal(step, title, caption, lines, hold=2600):
    """Show a terminal one line at a time, then hold the full screen."""
    frames = []
    for n in range(1, len(lines) + 1):
        im = page(step, title, caption)
        shown = lines[:n]
        if shown[-1][0].startswith("$ "):
            shown = shown[:-1] + [(shown[-1][0] + " _", shown[-1][1])]
        terminal(im, shown)
        frames.append((im, 700 if lines[n - 1][0].startswith("$ ") else 260))
    im = page(step, title, caption)
    terminal(im, lines)
    frames.append((im, hold))
    return frames


def title_card():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.line((80, 150, W - 80, 150), fill=ACCENT, width=2)
    d.text((W // 2, 195), "Rudrabha Mukherjee's", font=SERIF, fill=MUTED, anchor="mm")
    d.text((W // 2, 240), "Organic Visibility Audit", font=SERIF_B, fill=INK, anchor="mm")
    d.text((W // 2, 290), "A walkthrough in five steps, version 1.11.10", font=SERIF, fill=INK, anchor="mm")
    d.line((80, 330, W - 80, 330), fill=ACCENT, width=2)
    d.text((W // 2, 375), "Mock-up of a real session on example.com, a domain reserved for examples.",
           font=SERIF_S, fill=MUTED, anchor="mm")
    d.text((W // 2, 400), "All numbers come from a real run on 6 December 2026. No sound.",
           font=SERIF_S, fill=MUTED, anchor="mm")
    return [(im, 3800)]


def chat_card():
    frames = []
    caption = "Any skill-aware AI tool: Claude Code, Codex, Gemini, ChatGPT and others."
    user = "Run a page-level SEO audit of https://example.com."
    reply = [
        "Using Rudrabha Mukherjee's Organic Visibility Audit v1.11.10.",
        "Scope: one page. Date: 6 December 2026, IST.",
        "Step 0: version and file check passed (core files match).",
        "Next: plan the checks, scan the page, then check coverage.",
    ]
    for n in range(0, len(reply) + 1):
        im = page("Step 3 of 5", "Ask your AI tool for an audit", caption)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((W - 520, 110, W - 40, 160), radius=10, fill=(232, 228, 220))
        d.text((W - 500, 125), user, font=SANS, fill=INK)
        if n:
            d.rounded_rectangle((40, 180, W - 160, 200 + 28 * n), radius=10, fill=(255, 255, 255), outline=RULE)
            for i, line in enumerate(reply[:n]):
                d.text((60, 192 + 28 * i), line, font=SANS, fill=INK)
        frames.append((im, 900 if n < len(reply) else 3200))
    return frames


def report_card():
    im = page("Result", "The report: findings with evidence and a status",
              "Excerpt. Every finding names its factor, its evidence and how sure it is.")
    d = ImageDraw.Draw(im)
    cols = (40, 120, 220, 640)
    heads = ("Factor", "Status", "Evidence (example.com, 6 Dec 2026)", "Confidence")
    rows = [
        ("F039", "WARN", "No H1 heading on the page (h1_count 0)", "Auto-checked"),
        ("F041", "WARN", "No meta description", "Auto-checked"),
        ("F107", "WARN", "/sitemap.xml returns 404", "Auto-checked"),
        ("F183", "WARN", "One lab sample: 1094 ms to first byte", "Lab only"),
        ("F038", "PASS", "Title present: \"Example Domain\"", "Auto-checked"),
        ("F138", "PASS", "Page answers 200, no redirects", "Auto-checked"),
    ]
    y = 104
    for x, h in zip(cols, heads):
        d.text((x + 8, y), h, font=SANS_B, fill=INK)
    y += 30
    d.line((40, y - 4, W - 40, y - 4), fill=INK, width=1)
    for r in rows:
        for i, (x, v) in enumerate(zip(cols, r)):
            colour = ACCENT if (i == 1 and v == "WARN") else INK
            d.text((x + 8, y), v, font=SANS, fill=colour)
        y += 34
        d.line((40, y - 6, W - 40, y - 6), fill=RULE, width=1)
    d.text((48, y + 8), "Summary of the scan: 17 PASS, 11 WARN, 0 FAIL, 31 INFO.", font=SANS, fill=MUTED)
    return [(im, 5200)]


def end_card():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.line((80, 150, W - 80, 150), fill=ACCENT, width=2)
    d.text((W // 2, 200), "Free and open source", font=SERIF_B, fill=INK, anchor="mm")
    d.text((W // 2, 250), "Documents: CC BY 4.0.  Code: Apache-2.0.", font=SERIF, fill=INK, anchor="mm")
    d.text((W // 2, 295), "github.com/" + REPO, font=SERIF_S, fill=ACCENT, anchor="mm")
    d.text((W // 2, 335), "Check every download before installing: README, \"Check a download\".",
           font=SERIF_S, fill=MUTED, anchor="mm")
    d.line((80, 380, W - 80, 380), fill=ACCENT, width=2)
    d.text((W // 2, 420), "Conceived, designed and owned by Rudrabha Mukherjee.", font=SERIF_S, fill=MUTED,
           anchor="mm")
    return [(im, 4500)]


def build() -> list[tuple[Image.Image, int]]:
    frames = title_card()
    frames += reveal("Step 1 of 5", "Download the package and check it",
                     "Checksums and a signed build record prove the zip is the one GitHub built.", [
                         cmd("sha256sum -c SHA256SUMS.txt"),
                         out(f"{PKG}-chatgpt-v1.11.10.zip: OK", TERM_OK),
                         out(f"{PKG}-claude-v1.11.10.zip: OK", TERM_OK),
                         out(f"{PKG}-gemini-v1.11.10.zip: OK", TERM_OK),
                         cmd("gh attestation verify " + ZIP),
                         out("      --repo " + REPO),
                         out("Verification succeeded!", TERM_OK),
                     ])
    frames += reveal("Step 2 of 5", "Install it and let it check itself",
                     "The skill checks its own version and files before every audit.", [
                         cmd(f"unzip -q {ZIP} -d ~/.claude/skills/"),
                         cmd(f"python ~/.claude/skills/{PKG}/scripts/self_update.py status"),
                         out("Skill version 1.11.10, released 2026-12-06 (0 days ago)."),
                         out("Official pages checked locally: 0 of 291; last check: never."),
                         out("Pending changes to review: 0. Local notes in use: 0 (0 unconfirmed)."),
                         out("Core files: match the fingerprint list shipped with this package.", TERM_OK),
                     ])
    frames += chat_card()
    frames += reveal("Step 4 of 5", "The tool plans the checks and scans the page",
                     "Scripts collect the evidence first; personal data in pages is masked.", [
                         cmd("python scripts/coverage_check.py plan --have fetch --scope page --out plan.json"),
                         out('{"tools_available": ["fetch", "html"], "runnable": 203, "blocked_count": 119}'),
                         cmd("python scripts/seo_scan.py --url https://example.com --crawl 1 --out scan.json"),
                         cmd("python -c \"import json; print(json.load(open('scan.json'))['summary'])\""),
                         out("{'PASS': 17, 'WARN': 11, 'FAIL': 0, 'INFO': 31, 'NOT-VERIFIABLE': 0, ...}"),
                     ])
    frames += reveal("Step 5 of 5", "Coverage is reported honestly",
                     "The report must show all three counts and may not say \"complete\" while gaps remain.", [
                         cmd("python scripts/coverage_check.py verify --scan scan.json --plan plan.json"),
                         out(' "factors_total": 433,'),
                         out(' "factors_labelled": 59,        "labelled_percent": 13.6,'),
                         out(' "factors_auto_checked": 28,    "auto_checked_percent": 6.5,'),
                         out(' "factors_verified": 0,         "verified_percent": 0.0,'),
                         out("unassessed: 374  not verifiable: 0  quality problems: 0", TERM_WARN),
                     ], hold=4200)
    frames += report_card()
    frames += end_card()
    return frames


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="assets/walkthrough.gif")
    args = ap.parse_args()
    frames = build()
    pal = [f.convert("P", palette=Image.Palette.ADAPTIVE, colors=64) for f, _ in frames]
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    pal[0].save(args.out, save_all=True, append_images=pal[1:], duration=[ms for _, ms in frames],
                loop=0, optimize=True, disposal=1)
    print(f"{args.out}: {len(frames)} frames, {sum(ms for _, ms in frames) / 1000:.1f} s, "
          f"{Path(args.out).stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
