#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
"""Build the README picture pages: a comic-magazine quick guide, chapter dividers and the section cards.

The style is original: ink outlines, flat bold colours, speed lines, halftone dots, speech balloons,
caption boxes and bursts, drawn in CSS and SVG (no copied art, no outside images).

Each page is a small HTML page, rendered to a still PNG by a local Chrome or Edge in headless mode
(2x pixel density, so text stays sharp). Text is large on purpose: pages are 1200 px wide and GitHub
shows them at about 900 px, so 30 px text is read at about 22 px.

Every number and result line comes from the README and from the real 1.11.11 run on example.com
(6 December 2026, see tools/make_readme_media.py). Change both together.

Run: python tools/make_readme_pages.py            (writes assets/guide/*.png)
     python tools/make_readme_pages.py --html DIR (only writes the HTML, for checking)
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "guide"
PORTRAIT = (ROOT / "assets" / "rudrabha-mukherjee.png").as_uri()  # owner's portrait, not under the open licences
REPO = "github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee"

INK, PAPER, RED, YEL, CYAN, GRN, ORG = "#121212", "#FFFBF0", "#E5383B", "#FFD000", "#1FB6FF", "#22B573", "#FF8A00"


def star(n=16, jag=(0, 6, -4, 9, -2, 5, -7, 3)):
    """Points of a comic burst as a CSS polygon (outer and inner points alternate, slightly uneven)."""
    import math
    pts = []
    for k in range(n * 2):
        a = math.pi * k / n - math.pi / 2
        r = (50 + jag[k % len(jag)] * 0.35) if k % 2 == 0 else 36 + jag[(k + 3) % len(jag)] * 0.3
        pts.append(f"{50 + r * math.cos(a):.1f}% {50 + r * math.sin(a):.1f}%")
    return "polygon(" + ",".join(pts) + ")"


def outline(px, color=INK, drop=10):
    """Thick comic outline plus a hard drop shadow, made of text-shadows (works in every browser)."""
    s = [f"{x}px {y}px 0 {color}" for x in range(-px, px + 1, max(1, px // 2)) for y in range(-px, px + 1, max(1, px // 2))
         if abs(x) == px or abs(y) == px]
    return ",".join(s + [f"{drop}px {drop}px 0 {color}"])


def lines(c1, c2, at="50% 50%"):
    return f"background:repeating-conic-gradient(from 0deg at {at},{c1} 0deg 5deg,{c2} 5deg 10deg)"


CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:transparent;width:1200px}}
body{{font-family:Bahnschrift,'Segoe UI',Arial,sans-serif;color:{INK};-webkit-font-smoothing:antialiased}}
.page{{width:1150px;margin:10px 0 34px 10px;background:{PAPER};border:8px solid {INK};box-shadow:18px 18px 0 {INK};
 padding:0 20px 20px;display:flex;flex-direction:column;gap:18px}}
.mast{{display:flex;align-items:center;justify-content:space-between;background:{INK};color:#fff;margin:0 -20px;padding:12px 24px}}
.logo{{font:52px/1 Impact,'Arial Black',sans-serif;color:{YEL};letter-spacing:2px;white-space:nowrap}}
.logo small{{display:block;font:700 19px/1 Bahnschrift;color:#fff;letter-spacing:3px;margin-top:8px}}
.lvl{{background:{RED};color:#fff;font:40px/1 Impact;padding:8px 18px 6px;border:4px solid #fff;transform:rotate(2deg);white-space:nowrap}}
.pn{{position:relative;border:6px solid {INK};overflow:hidden;background:{PAPER}}}
.row{{display:flex;gap:18px}}
.ht::after{{content:"";position:absolute;inset:0;pointer-events:none;
 background-image:radial-gradient(rgba(0,0,0,.30) 2.6px,transparent 3.1px);background-size:14px 14px;
 -webkit-mask-image:linear-gradient(120deg,transparent 30%,#000 100%)}}
.title{{font:150px/.9 Impact,'Arial Black',sans-serif;text-transform:uppercase;color:{YEL};text-shadow:{outline(6)};letter-spacing:2px}}
.title.w{{color:#fff}}
.cap{{display:inline-block;background:{YEL};border:5px solid {INK};font:700 27px/1.1 Bahnschrift;text-transform:uppercase;
 letter-spacing:1px;padding:9px 16px 8px;position:relative;z-index:2}}
.pn>.cap{{position:absolute;top:-5px;left:-5px}}
.bal{{position:relative;background:#fff;border:5px solid {INK};border-radius:44px;padding:24px 34px;font:600 37px/1.25 Bahnschrift;z-index:2}}
.bal::before,.bal::after{{content:"";position:absolute;width:0;height:0;border-style:solid}}
.bal::before{{left:80px;bottom:-46px;border-width:46px 38px 0 0;border-color:{INK} transparent transparent transparent}}
.bal::after{{left:87px;bottom:-34px;border-width:35px 26px 0 0;border-color:#fff transparent transparent transparent}}
.bal.r::before{{left:auto;right:80px;border-width:46px 0 0 38px}}
.bal.r::after{{left:auto;right:87px;border-width:35px 0 0 26px}}
.who{{font:34px/1 Impact;color:{RED};letter-spacing:1px;margin-right:10px}}
.code{{font:700 28px/1.35 Consolas,'Courier New',monospace;background:#FFF0A8;padding:2px 8px;white-space:nowrap}}
.burst{{position:relative;display:grid;place-items:center;text-align:center}}
.burst::before,.burst::after{{content:"";position:absolute;clip-path:{star()}}}
.burst::before{{inset:0;background:{INK}}}
.burst::after{{inset:12px;background:var(--b,{YEL})}}
.burst span{{position:relative;z-index:1;font:64px/.95 Impact;text-transform:uppercase;transform:rotate(-6deg)}}
.ck{{display:flex;align-items:center;gap:18px;font:700 36px/1.2 Bahnschrift;margin:12px 0}}
.ck b{{display:inline-grid;place-items:center;width:52px;height:52px;background:{GRN};border:5px solid {INK};color:#fff;
 font:34px/1 Impact;flex:none}}
.strip{{background:{YEL};color:{INK};border-top:6px solid {INK};font:600 31px/1.3 Bahnschrift;padding:18px 26px;margin:0 -20px -20px}}
.strip b{{color:{RED};font:34px Impact;letter-spacing:1px;margin-right:10px}}
.big{{font:170px/.85 Impact;text-shadow:{outline(5, INK, 9)};letter-spacing:2px}}
.lab{{font:44px/1 Impact;letter-spacing:2px;margin-top:14px}}
.txt{{font:600 31px/1.3 Bahnschrift}}
.h2{{font:60px/1 Impact;text-transform:uppercase;letter-spacing:1px}}
.stamp{{display:inline-block;border:6px solid currentColor;font:44px/1 Impact;padding:6px 16px 4px;transform:rotate(-7deg);letter-spacing:2px;background:#fff}}
.badge{{display:inline-grid;place-items:center;width:84px;height:84px;border-radius:50%;background:{RED};color:#fff;
 border:5px solid {INK};font:52px/1 Impact;flex:none;box-shadow:5px 5px 0 {INK}}}
.dv{{position:relative;width:1168px;height:230px;margin:6px 0 4px 4px}}
.dv .k,.dv .c{{position:absolute;clip-path:polygon(0 22%,100% 0,100% 78%,0 100%)}}
.dv .k{{inset:20px 0 20px 0;background:{INK}}}
.dv .c{{inset:30px 10px 30px 10px}}
.dv .t{{position:absolute;left:50%;top:50%;transform:translate(-50%,-56%) rotate(-3deg);background:#fff;border:7px solid {INK};
 box-shadow:12px 12px 0 {INK};padding:4px 40px 0;font:112px/1.05 Impact;letter-spacing:4px;white-space:nowrap}}
.dv .s{{position:absolute;right:120px;bottom:6px;transform:rotate(3deg);z-index:2}}
"""


def mast(right):
    return (f'<div class="mast"><div class="logo">ORGANIC VISIBILITY AUDIT<small>BY RUDRABHA MUKHERJEE · VERSION 1.11.12</small></div>'
            f'<div class="lvl">{right}</div></div>')


def burst(text, w, h, color=YEL, size=64, ink=INK):
    return (f'<div class="burst" style="width:{w}px;height:{h}px;--b:{color}">'
            f'<span style="font-size:{size}px;color:{ink}">{text}</span></div>')


LENS = f"""<svg width="310" height="310" viewBox="0 0 360 360" style="transform:rotate(-8deg)">
<defs><pattern id="d" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="2.6" fill="#0d6ea6"/></pattern></defs>
<rect x="208" y="218" width="44" height="150" rx="14" transform="rotate(-45 230 293)" fill="{RED}" stroke="{INK}" stroke-width="10"/>
<circle cx="145" cy="145" r="118" fill="{CYAN}" stroke="{INK}" stroke-width="22"/>
<circle cx="145" cy="145" r="107" fill="url(#d)" opacity=".45"/>
<path d="M78 112 A72 72 0 0 1 130 72" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"/>
<text x="148" y="200" text-anchor="middle" font-family="Impact" font-size="170" fill="#fff" stroke="{INK}" stroke-width="9" paint-order="stroke">?</text>
</svg>"""


def head(text, bg, cls="title", cap=None, size=130):
    c = f'<div class="cap">{cap}</div>' if cap else ""
    return (f'<div class="pn ht" style="{bg};padding:{78 if cap else 34}px 40px 40px">{c}'
            f'<div class="{cls}" style="font-size:{size}px;transform:rotate(-2deg)">{text}</div></div>')


def tile(n, label, color, note):
    return (f'<div class="pn" style="flex:1;padding:30px 10px 26px;text-align:center;background:#fff">'
            f'<div class="big" style="color:{color}">{n}</div><div class="lab" style="color:{INK}">{label}</div>'
            f'<div class="txt" style="font-size:24px;margin-top:6px">{note}</div></div>')


def finding(code, title, text, color):
    return (f'<div class="pn ht" style="flex:1;padding:34px 26px 30px;background:#fff">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">'
            f'<span class="stamp" style="color:{color}">WARN</span><span class="txt" style="font-size:26px">{code}</span></div>'
            f'<div class="h2" style="margin:30px 0 16px;font-size:50px">{title}</div><div class="txt">{text}</div></div>')


def cell(n, title, text, color):
    return (f'<div class="pn" style="flex:1;padding:26px 26px 30px;background:#fff">'
            f'<div style="display:flex;align-items:center;gap:18px;margin-bottom:18px">'
            f'<span class="badge" style="background:{color}">{n}</span>'
            f'<span class="h2" style="font-size:46px">{title}</span></div><div class="txt">{text}</div></div>')


HERO = f"""
<div class="mast"><div class="logo" style="font-size:30px;letter-spacing:3px">AN OPEN SKILL · WEBSITES AND YOUTUBE</div>
 <div class="lvl">VERSION 1.11.12</div></div>
<div class="pn ht" style="{lines(RED, '#F2545B', '78% 48%')};height:640px">
 <div class="cap" style="position:absolute;top:-5px;left:-5px">Rudrabha Mukherjee's</div>
 <div style="position:absolute;left:40px;top:86px;transform:rotate(-3deg);z-index:2">
  <div class="title" style="font-size:132px;line-height:.98">Organic</div>
  <div class="title w" style="font-size:132px;line-height:.98">Visibility</div>
  <div class="title" style="font-size:132px;line-height:.98">Audit</div></div>
 <div style="position:absolute;left:46px;bottom:34px;display:flex;gap:16px;z-index:2">
  <span class="stamp" style="color:{INK};transform:rotate(-4deg)">SEO</span><span class="stamp" style="color:{INK};transform:rotate(3deg)">AEO</span>
  <span class="stamp" style="color:{INK};transform:rotate(-2deg)">GEO</span><span class="stamp" style="color:{RED};transform:rotate(4deg)">YOUTUBE</span></div>
 <div style="position:absolute;right:70px;top:120px;width:340px;height:340px;border-radius:50%;background:{YEL};border:10px solid {INK};
  box-shadow:14px 14px 0 {INK};display:grid;place-items:center;z-index:3">
  <img src="{PORTRAIT}" style="width:290px;height:290px;border-radius:50%;border:8px solid {INK}"></div>
 <div style="position:absolute;right:44px;top:486px;transform:rotate(2deg);z-index:3"><span class="cap" style="background:#fff;font-size:28px">Created by Rudrabha Mukherjee</span></div>
 <div style="position:absolute;right:6px;top:14px;z-index:4">{burst('EVIDENCE,<br>NOT GUESSES!', 250, 170, YEL, 36)}</div>
</div>
<div class="strip" style="text-align:center"><b>FOR</b> Claude · ChatGPT · Codex · Gemini · Antigravity <b style="margin-left:14px">·</b> No ranking promises.</div>"""


PAGES = {
    "hero-cover": HERO,
    "guide-0-cover": mast("ISSUE #1") + f"""
<div class="pn ht" style="{lines(RED, '#F2545B', '72% 48%')};height:640px">
 <div class="cap" style="position:absolute;top:-5px;left:-5px">YOUR FIRST AUDIT · IN THREE LEVELS</div>
 <div class="title" style="position:absolute;left:44px;top:118px;transform:rotate(-3deg);font-size:128px">Can Google<br>find your<br>website?</div>
 <div style="position:absolute;right:36px;top:70px">{LENS}</div>
 <div style="position:absolute;right:30px;bottom:24px">{burst('AND AI<br>ANSWERS?', 340, 230, YEL, 58)}</div>
</div>
<div class="pn" style="background:{INK};color:#fff;padding:26px 34px"><div class="txt" style="font-size:38px">
 This skill checks it for you, <span style="color:{YEL}">with evidence.</span> Websites and YouTube. No coding.</div></div>
<div class="row">
 <div class="pn ht" style="{lines(CYAN, '#5CCBFF', '20% 20%')};padding:26px 30px 30px"><div class="big" style="color:#fff">1</div>
  <div class="h2" style="margin-top:14px">Install</div><div class="txt">Copy one line. Paste it.</div></div>
 <div class="pn ht" style="{lines(YEL, '#FFE15A', '20% 20%')};padding:26px 30px 30px"><div class="big" style="color:#fff">2</div>
  <div class="h2" style="margin-top:14px">Ask</div><div class="txt">One question starts the audit.</div></div>
 <div class="pn ht" style="{lines(RED, '#F2545B', '20% 20%')};padding:26px 30px 30px"><div class="big" style="color:#fff">3</div>
  <div class="h2" style="margin-top:14px;color:#fff">Fix</div><div class="txt" style="color:#fff">Clear findings, with evidence.</div></div>
</div>""",
    "guide-1-install": mast("LEVEL 1 OF 3") + head("Copy one line.<br>Paste it.", lines(CYAN, "#5CCBFF", "85% 40%"), "title w",
                                                   "In Claude Code, Codex, Gemini CLI or Antigravity") + f"""
<div class="pn" style="padding:80px 34px 70px;background:#fff">
 <div class="cap" style="position:absolute;top:-5px;left:-5px">Step 1 · You type</div>
 <div class="bal"><span class="who">YOU:</span>Install the Organic Visibility Audit skill from this repository:<br>
  <span class="code">{REPO[:22]}</span><br><span class="code">{REPO[22:]}</span></div></div>
<div class="row">
 <div class="pn" style="flex:1.45;padding:80px 34px 64px;background:#fff">
  <div class="cap" style="position:absolute;top:-5px;left:-5px">Step 2 · Your AI checks every file</div>
  <div class="bal r"><span class="who">YOUR AI:</span>
   <div class="ck"><b>✓</b>Checksum OK</div><div class="ck"><b>✓</b>Signed build record OK</div>
   <div class="ck"><b>✓</b>Version 1.11.12 installed</div></div></div>
 <div class="pn ht" style="flex:1;{lines(YEL, '#FFE15A')};display:grid;place-items:center">
  {burst('INSTALLED!', 400, 300, '#fff', 66, RED)}</div>
</div>
<div class="strip"><b>CHAT APP?</b> In the ChatGPT, Claude or Gemini app, download one zip and upload it in Skills.</div>""",
    "guide-2-ask": mast("LEVEL 2 OF 3") + head("Ask one<br>question.", lines(YEL, "#FFE15A", "85% 40%"), "title w",
                                                "Then let the scripts work") + f"""
<div class="row">
 <div class="pn" style="flex:1.25;padding:80px 30px 70px;background:#fff">
  <div class="cap" style="position:absolute;top:-5px;left:-5px">You ask</div>
  <div class="bal"><span class="who">YOU:</span>Audit the organic visibility of <span class="code">https://example.com</span></div></div>
 <div class="pn ht" style="flex:1;{lines(INK, '#2B2B2B', '30% 50%')};padding:44px 34px;color:#fff;display:flex;flex-direction:column;justify-content:center">
  <div class="title" style="font-size:84px;transform:rotate(-3deg)">Scripts<br>go first!</div>
  <div class="txt" style="margin-top:22px;font-size:34px">Your AI reads only <span style="color:{YEL}">a short summary.</span></div></div>
</div>
<div class="pn" style="padding:76px 22px 24px;background:{PAPER}">
 <div class="cap" style="position:absolute;top:-5px;left:-5px">The score</div>
 <div class="row">{tile(17, 'PASS', GRN, 'checks passed')}{tile(10, 'WARN', ORG, 'worth fixing')}{tile(0, 'FAIL', RED, 'nothing broken')}{tile(32, 'INFO', CYAN, 'for your notes')}</div>
</div>
<div class="strip"><b>REAL RESULT.</b> Scripts-only pass on example.com, 6 December 2026, package 1.11.11.</div>""",
    "guide-3-fix": mast("LEVEL 3 OF 3") + head("Fix what<br>it finds.", lines(RED, "#F2545B", "85% 40%"), "title",
                                               "Every finding names the factor") + f"""
<div class="row">
 {finding('F039', 'No main heading', 'The page has no H1 heading.', ORG)}
 {finding('F041', 'No meta description', 'Search engines pick their own snippet text.', ORG)}
 {finding('F107', 'Sitemap not found', 'sitemap.xml returns 404.', ORG)}
</div>
<div class="pn ht" style="background:{INK};padding:34px 40px;display:flex;align-items:center;gap:30px">
 <div class="title" style="font-size:72px;flex:1">Evidence for<br>every finding.</div>
 {burst('FIX IT!', 300, 220, YEL, 64, RED)}
</div>
<div class="strip"><b>REAL FINDINGS.</b> From example.com. Every factor gets a status: nothing is hidden.</div>""",
    "guide-4-done": mast("ALL 3 LEVELS DONE") + f"""
<div class="pn ht" style="{lines(YEL, '#FFE15A')};height:560px;display:grid;place-items:center">
 {burst('MISSION<br>COMPLETE!', 860, 470, RED, 124, '#fff')}</div>
<div class="pn" style="background:{INK};padding:34px 40px;text-align:center">
 <div class="title" style="font-size:96px">Now audit any<br>site you own.</div></div>
<div class="row">
 <div class="pn" style="padding:30px;background:#fff;text-align:center"><span class="stamp" style="color:{RED}">RULE 1</span>
  <div class="txt" style="margin-top:24px">Only sites you own or may audit.</div></div>
 <div class="pn" style="padding:30px;background:#fff;text-align:center"><span class="stamp" style="color:{RED}">RULE 2</span>
  <div class="txt" style="margin-top:24px">No ranking promises.</div></div>
 <div class="pn" style="padding:30px;background:#fff;text-align:center"><span class="stamp" style="color:{RED}">RULE 3</span>
  <div class="txt" style="margin-top:24px">Evidence for every finding.</div></div>
</div>""",
    "card-glance": mast("AT A GLANCE") + f"""
<div class="row">{tile(433, 'WEBSITE FACTORS', YEL, 'SEO, AEO and GEO')}{tile(41, 'FIELD CHECKS', CYAN, 'in the same catalogue')}{tile(66, 'YOUTUBE FACTORS', RED, 'official Data API')}</div>
<div class="row">{tile(311, 'SOURCE RECORDS', CYAN, '279 of them official')}{tile(82, 'SCRIPT CHECKS', GRN, 'factor IDs, no AI model')}{tile(4, 'SKILL PACKAGES', YEL, 'Claude, ChatGPT, Gemini')}</div>""",
    "card-install-paths": mast("HOW TO INSTALL") + head("Two ways to install.", lines(CYAN, "#5CCBFF", "85% 40%"), "title w", None, 104) + f"""
<div class="row" style="align-items:stretch">
 <div class="pn" style="flex:1;padding:34px 34px 30px;background:#fff">
  <div class="h2" style="color:{CYAN};text-shadow:{outline(3, INK, 5)}">AI coding tools</div>
  <div class="txt" style="margin:16px 0">Claude Code (also the Code tab of the Claude desktop app), Codex CLI and the Codex app, Gemini CLI and Antigravity.</div>
  <div class="bal" style="font-size:32px;padding:18px 26px">Paste the link. It checks every file. Ask for an audit.</div></div>
 <div style="display:grid;place-items:center;width:150px;flex:none">{burst('OR', 150, 150, YEL, 60)}</div>
 <div class="pn" style="flex:1;padding:34px 34px 30px;background:#fff">
  <div class="h2" style="color:{RED};text-shadow:{outline(3, INK, 5)}">Chat apps</div>
  <div class="txt" style="margin:16px 0">ChatGPT, the Claude app and the Gemini app cannot install from a link.</div>
  <div class="bal" style="font-size:32px;padding:18px 26px">Download the matching zip. Check it. Upload it in Skills.</div></div>
</div>""",
    "card-audit-flow": mast("HOW AN AUDIT RUNS") + head("Cheapest checks first.", lines(YEL, "#FFE15A", "85% 40%"), "title w", None, 96) + f"""
<div class="row">{cell(1, 'You name it', 'A site, saved HTML or a YouTube channel.', CYAN)}{cell(2, 'Scripts scan', 'Read-only, hard limits. No AI model inside.', GRN)}{cell(3, 'AI reviews', 'Only what scripts cannot check. The main AI cost.', ORG)}</div>
<div class="row">{cell(4, 'Coverage check', 'Every factor gets a status.', RED)}{cell(5, 'The report', 'Evidence, severity and fixes, grouped by root cause.', INK)}</div>""",
    "card-why": mast("WHY IT IS DIFFERENT") + head("Six promises it keeps.", lines(RED, "#F2545B", "85% 40%"), "title", None, 96) + f"""
<div class="row">{cell(1, 'Evidence first', 'No invented findings, no ranking promises.', CYAN)}{cell(2, 'Lower AI cost', 'Scripts do the heavy checks. Your AI reads a short summary.', GRN)}{cell(3, 'Nothing hidden', 'Labelled, auto-checked and verified counts, separately.', ORG)}</div>
<div class="row">{cell(4, 'Safe and private', 'Read-only, private addresses refused, personal data masked.', RED)}{cell(5, 'Myth guards', 'Refuses SEO and YouTube myths that official sources contradict.', INK)}{cell(6, 'Verified releases', 'Checksums and signed build records for every zip.', CYAN)}</div>""",
}

DIVIDERS = {
    "divider-level-1": ("LEVEL 1", "INSTALL", CYAN, "#5CCBFF"),
    "divider-level-2": ("LEVEL 2", "ASK", YEL, "#FFE15A"),
    "divider-level-3": ("LEVEL 3", "FIX", RED, "#F2545B"),
    "divider-complete": ("LEVEL UP!", "MISSION COMPLETE", GRN, "#4FD08E"),
}


def divider(title, sub, c1, c2):
    return (f'<div class="dv"><div class="k"></div><div class="c ht" style="{lines(c1, c2)}"></div>'
            f'<div class="t">{title}</div><div class="s cap" style="font-size:32px;background:#fff">{sub}</div></div>')


def html(body, divider=False):
    inner = body if divider else f'<div class="page" id="p">{body}</div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inner}</body></html>'


def browser():
    for c in [os.environ.get("CHROME", ""), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", shutil.which("google-chrome") or "",
              shutil.which("chromium") or "", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]:
        if c and Path(c).exists():
            return c
    sys.exit("No Chrome or Edge found. Set CHROME to its path.")


def crop(png):
    """Cut the transparent space under the page (needs Pillow; without it the page keeps its full height)."""
    try:
        from PIL import Image
    except ImportError:
        print("  note: Pillow not found, image not cropped")
        return
    im = Image.open(png)
    box = im.getchannel("A").getbbox()
    if box:
        im.crop((0, 0, im.width, box[3])).save(png, optimize=True)


def render(exe, src, png, w, h, prof):
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={prof}",
                    "--force-device-scale-factor=2", "--default-background-color=00000000",
                    f"--window-size={w},{h}", f"--screenshot={png}", src.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)


def main():
    only_html = "--html" in sys.argv
    work = Path(sys.argv[sys.argv.index("--html") + 1]) if only_html else Path(tempfile.mkdtemp())
    work.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(n, html(b), 1200, 2000) for n, b in PAGES.items()]
    jobs += [(n, html(divider(*v), True), 1200, 260) for n, v in DIVIDERS.items()]
    exe = None if only_html else browser()
    for name, page, w, h in jobs:
        src = work / f"{name}.html"
        src.write_text(page, encoding="utf-8")
        if exe:
            dest = (ROOT / "assets" if name == "hero-cover" else OUT) / f"{name}.png"
            render(exe, src, dest, w, h, work / "profile")
            crop(dest)
            print("wrote", dest.relative_to(ROOT))
    if not only_html:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
