#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
"""Build the README section cards (dark and light SVG pairs, short motion on load).

Cards: a story-style quick guide (three missions), at a glance (key numbers), two ways to install, how an audit runs, why it is different.
Every number and sentence is taken from the README itself; change both together.
Run: python tools/make_readme_cards.py   (writes assets/card-*-dark.svg and assets/card-*-light.svg)
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
HEAD = "<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->\n<!-- SPDX-License-Identifier: CC-BY-4.0 -->\n"

THEMES = {
    "dark": dict(bg="#0D1424", card="#131C30", line="#24304A", text="#E2E8F0", sub="#94A3B8",
                 accent="#E0A458", accent2="#5BD08F", dim="#64748B", glow="#E0A458"),
    "light": dict(bg="#F8FAFC", card="#FFFFFF", line="#E2E8F0", text="#0F172A", sub="#475569",
                  accent="#B7791F", accent2="#15803D", dim="#94A3B8", glow="#B7791F"),
}
FONT = "font-family:'Segoe UI',-apple-system,'Helvetica Neue',Helvetica,Arial,sans-serif"


def style(n):
    """Fade-up keyframes for n staggered items (runs once on load)."""
    css = [f"text{{{FONT}}}", ".m{font-family:Consolas,'SF Mono',Menlo,monospace}",
           "@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}",
           "@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}",
           "@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}",
           ".g{transform-box:fill-box;transform-origin:left center;animation:grow 1.6s ease-out backwards}",
           ".p{animation:pulse 2.4s ease-in-out infinite}"]
    for i in range(n):
        css.append(f".a{i}{{animation:up .7s ease-out {0.15 + i * 0.14:.2f}s backwards}}")
    # Content is fully visible without motion; motion is only added on top, and switched off on request.
    css.append("@media (prefers-reduced-motion:reduce){.g,.p,[class^=a]{animation:none}}")
    return "<style>" + "".join(css) + "</style>"


def svg(w, h, title, body, t, n):
    return (HEAD + f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t"><title id="t">{escape(title)}</title>{style(n)}'
            f'<rect width="{w}" height="{h}" rx="18" fill="{t["bg"]}"/>{body}</svg>\n')


def txt(x, y, s, size, fill, weight=400, anchor="start", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{c}>{escape(s)}</text>')


def kicker(t, x, y, label):
    return (f'<rect x="{x}" y="{y - 13}" width="4" height="16" rx="2" fill="{t["accent"]}"/>'
            + txt(x + 14, y, label.upper(), 13, t["accent"], 700) )


# ---------- 1. At a glance ----------
GLANCE = [("433", "website factors", "SEO, AEO and GEO"), ("41", "field checks", "in the same catalogue"),
          ("66", "YouTube factors", "official Data API"), ("311", "source records", "279 official"),
          ("0", "AI tokens", "for the script pass"), ("4", "skill packages", "Claude, ChatGPT, Gemini")]


def glance(t):
    w, h = 1200, 210
    b = [kicker(t, 36, 44, "At a glance · version 1.11.11")]
    cw = (w - 72 - 5 * 16) / 6
    for i, (num, lab, sub) in enumerate(GLANCE):
        x = 36 + i * (cw + 16)
        b.append(f'<g class="a{i}"><rect x="{x:.0f}" y="66" width="{cw:.0f}" height="116" rx="14" fill="{t["card"]}" '
                 f'stroke="{t["line"]}"/>'
                 + txt(x + 20, 122, num, 44, t["accent"], 700)
                 + txt(x + 20, 148, lab, 15, t["text"], 600)
                 + txt(x + 20, 168, sub, 12.5, t["sub"]) + "</g>")
    b.append(f'<rect class="g" x="36" y="192" width="{w - 72}" height="2" rx="1" fill="{t["accent"]}" opacity=".55"/>')
    return svg(w, h, "At a glance: 433 website factors and 41 field checks, 66 YouTube factors, 311 source records "
                     "(279 official), zero AI tokens for the script pass, four skill packages.", "".join(b), t, 6)


# ---------- 2. Two ways to install ----------
def paths(t):
    w, h = 1200, 300
    b = [kicker(t, 36, 44, "Two ways to install")]
    cols = [("AI coding tools", "Paste one line. The tool installs and checks itself.",
             ["Claude Code (also the Code tab of the Claude desktop app)", "Codex CLI and the Codex app",
              "Gemini CLI and Antigravity"], ["Paste the link", "It verifies every file", "Ask for an audit"]),
            ("Chat apps", "They cannot install from a link: upload one zip.",
             ["ChatGPT: the -chatgpt- zip", "Claude app: the -claude- zip", "Gemini app: the -gemini-app- zip"],
             ["Download the zip", "Check it", "Upload it in Skills"])]
    for i, (head, sub, items, flow) in enumerate(cols):
        x = 36 + i * 572
        g = [f'<rect x="{x}" y="64" width="556" height="212" rx="16" fill="{t["card"]}" stroke="{t["line"]}"/>',
             txt(x + 26, 102, head, 24, t["text"], 700), txt(x + 26, 128, sub, 14.5, t["sub"])]
        for k, it in enumerate(items):
            y = 160 + k * 26
            g.append(f'<circle cx="{x + 32}" cy="{y - 5}" r="4" fill="{t["accent"]}"/>' + txt(x + 46, y, it, 14.5, t["text"]))
        fx = x + 26
        for k, step in enumerate(flow):
            sx = fx + k * 178
            g.append(f'<rect x="{sx}" y="236" width="160" height="28" rx="14" fill="none" stroke="{t["accent"]}" opacity=".8"/>'
                     + txt(sx + 80, 255, f"{k + 1}  {step}", 12.5, t["accent"], 600, "middle"))
            if k < 2:
                g.append(f'<path class="p" d="M{sx + 163} 250 h12" stroke="{t["accent"]}" stroke-width="2"/>')
        b.append(f'<g class="a{i}">' + "".join(g) + "</g>")
    return svg(w, h, "Two ways to install. AI coding tools (Claude Code, also the Code tab of the Claude desktop app; "
                     "Codex CLI and the Codex app; Gemini CLI and Antigravity): paste the link, it verifies every file, "
                     "ask for an audit. Chat apps (ChatGPT, Claude app, Gemini app): download the matching zip, check it, "
                     "upload it in Skills.", "".join(b), t, 2)


# ---------- 3. How an audit runs ----------
FLOW = [("You name it", "a site, saved HTML", "or a YouTube channel"), ("Scripts scan", "read-only, hard limits,", "zero AI tokens"),
        ("The AI reviews", "only what scripts", "cannot check"), ("Coverage check", "every factor gets", "a status"),
        ("The report", "evidence, severity,", "fixes by root cause")]


def flow(t):
    w, h = 1200, 230
    b = [kicker(t, 36, 44, "How an audit runs")]
    cw, gap = 208, 21
    b.append(f'<rect x="60" y="111" width="{w - 120}" height="2" fill="{t["line"]}"/>'
             f'<rect class="g" x="60" y="111" width="{w - 120}" height="2" fill="{t["accent"]}" style="animation-duration:2.4s"/>')
    for i, (a, s1, s2) in enumerate(FLOW):
        x = 36 + i * (cw + gap)
        b.append(f'<g class="a{i}"><rect x="{x}" y="70" width="{cw}" height="140" rx="14" fill="{t["card"]}" stroke="{t["line"]}"/>'
                 f'<circle cx="{x + 34}" cy="104" r="17" fill="{t["accent"]}"/>'
                 + txt(x + 34, 110, str(i + 1), 16, t["bg"], 700, "middle")
                 + txt(x + 62, 110, a, 17, t["text"], 700)
                 + txt(x + 20, 158, s1, 14, t["sub"]) + txt(x + 20, 180, s2, 14, t["sub"]) + "</g>")
    return svg(w, h, "How an audit runs: 1 you name it (a site, saved HTML or a YouTube channel); 2 scripts scan, "
                     "read-only with hard limits and zero AI tokens; 3 the AI reviews only what scripts cannot check; "
                     "4 the coverage check gives every factor a status; 5 the report gives evidence, severity and fixes "
                     "grouped by root cause.", "".join(b), t, 5)


# ---------- 4. Why it is different ----------
WHY = [("Evidence first", "No invented findings, no ranking", "promises. Evidence class, confidence, severity."),
       ("Cheap to run", "Scripts do the first pass with zero", "AI tokens. The AI reads a short summary."),
       ("Nothing skipped silently", "Labelled, auto-checked and verified", "counts are reported separately."),
       ("Safe and private", "Read-only, hard limits, private", "addresses refused, personal data masked."),
       ("Myth guards", "Refuses popular SEO and YouTube", "myths that official sources contradict."),
       ("Verifiable releases", "Checksums and signed build records", "for every zip, built from its tag.")]


def why(t):
    w, h = 1200, 380
    b = [kicker(t, 36, 44, "Why it is different")]
    cw, ch = 365, 140
    for i, (head, l1, l2) in enumerate(WHY):
        x = 36 + (i % 3) * (cw + 16.5)
        y = 66 + (i // 3) * (ch + 16)
        b.append(f'<g class="a{i}"><rect x="{x:.0f}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="{t["card"]}" stroke="{t["line"]}"/>'
                 f'<rect x="{x:.0f}" y="{y}" width="{cw}" height="4" rx="2" fill="{t["accent"]}" opacity=".9"/>'
                 + txt(x + 24, y + 48, head, 20, t["text"], 700)
                 + txt(x + 24, y + 84, l1, 14.5, t["sub"]) + txt(x + 24, y + 106, l2, 14.5, t["sub"]) + "</g>")
    return svg(w, h, "Why it is different: evidence first; cheap to run (zero AI tokens for the script pass); nothing "
                     "skipped silently; safe and private; myth guards; verifiable releases with checksums and signed "
                     "build records.", "".join(b), t, 6)


# ---------- 5. Your first audit in three missions (story-style quick guide) ----------
# Every AI line comes from a real 1.11.11 run on example.com (6 December 2026); see tools/make_readme_media.py.
MISSIONS = [
    ("MISSION 1", "Install", [
        ("you", ["Install the Organic Visibility Audit", "skill from this repository: <link>"]),
        ("ai", ["Checksum OK. Signed build record OK.", "Version 1.11.11 installed."])]),
    ("MISSION 2", "Ask", [
        ("you", ["Audit the organic visibility", "of https://example.com"]),
        ("ai", ["Scripts first, zero AI tokens:", "PASS 17 · WARN 10 · FAIL 0"])]),
    ("MISSION 3", "Read and fix", [
        ("ai", ["WARN F041: no meta description", "WARN F107: sitemap.xml returns 404"]),
        ("ai", ["Every factor has a status.", "Nothing is hidden."])]),
]

TIPS = ["Chat app? Upload the zip instead.", "Works for a site, saved HTML or YouTube.", "Fix, then run the audit again."]


def story(t):
    w, h = 1200, 470
    cyc = 12  # seconds for one loop of the highlight
    css = (f"@keyframes hi{{0%,4%{{stroke-opacity:.25}}8%,30%{{stroke-opacity:1}}36%,100%{{stroke-opacity:.25}}}}"
           f"@keyframes fill{{0%{{transform:scaleX(0)}}90%,100%{{transform:scaleX(1)}}}}"
           f"@keyframes done{{0%,85%{{opacity:.25}}92%,100%{{opacity:1}}}}"
           f".h0,.h1,.h2{{animation:hi {cyc}s linear infinite}}.h1{{animation-delay:{cyc / 3:.0f}s}}.h2{{animation-delay:{2 * cyc / 3:.0f}s}}"
           f".bar{{transform-box:fill-box;transform-origin:left center;animation:fill {cyc}s linear infinite}}"
           f".dn{{animation:done {cyc}s linear infinite}}"
           "@media (prefers-reduced-motion:reduce){.h0,.h1,.h2,.bar,.dn{animation:none}}")
    b = [f"<style>{css}</style>", kicker(t, 36, 44, "Quick guide · your first audit in three missions")]
    b.append(txt(w - 36, 44, "Real lines from a real run · example.com", 13, t["sub"], 400, "end"))
    pw, gap = 364, 18
    for i, (tag, name, msgs) in enumerate(MISSIONS):
        x = 36 + i * (pw + gap)
        g = [f'<rect x="{x}" y="66" width="{pw}" height="318" rx="18" fill="{t["card"]}" stroke="{t["line"]}"/>',
             f'<rect class="h{i}" x="{x}" y="66" width="{pw}" height="318" rx="18" fill="none" stroke="{t["accent"]}" '
             f'stroke-width="2.5" stroke-opacity=".25"/>',
             txt(x + 24, 104, tag, 13, t["accent"], 700), txt(x + 24, 136, name, 26, t["text"], 700),
             txt(x + pw - 24, 104, f"{i + 1}/3", 13, t["dim"], 700, "end")]
        y = 162
        for who, lines in msgs:
            bh = 34 + 21 * len(lines)
            if who == "you":
                bx, bw, fill, col, lab = x + 70, pw - 94, t["accent"], t["bg"], "YOU"
                g.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{fill}" opacity=".95"/>')
            else:
                bx, bw, fill, col, lab = x + 24, pw - 94, t["bg"], t["text"], "YOUR AI"
                g.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{fill}" stroke="{t["line"]}"/>')
            g.append(txt(bx + 16, y + 20, lab, 10.5, col if who == "you" else t["accent2"], 700))
            for k, ln in enumerate(lines):
                g.append(txt(bx + 16, y + 42 + k * 21, ln, 13.5, col, 600 if who == "you" else 400))
            y += bh + 16
        g.append(f'<rect x="{x + 24}" y="{y + 6}" width="18" height="3" rx="1.5" fill="{t["accent"]}"/>'
                 + txt(x + 50, y + 12, TIPS[i], 13, t["sub"]))
        b.append(f'<g class="a{i}">' + "".join(g) + "</g>")
    b.append(f'<rect x="36" y="410" width="{w - 290}" height="10" rx="5" fill="{t["line"]}"/>'
             f'<rect class="bar" x="36" y="410" width="{w - 290}" height="10" rx="5" fill="{t["accent"]}"/>')
    b.append(f'<g class="dn"><rect x="{w - 236}" y="396" width="200" height="38" rx="19" fill="none" stroke="{t["accent2"]}" stroke-width="2"/>'
             + txt(w - 136, 421, "Mission complete", 15, t["accent2"], 700, "middle") + "</g>")
    b.append(txt(36, 452, "Chat apps (ChatGPT, Claude app, Gemini app): upload one zip instead of mission 1.", 13, t["sub"]))
    return svg(w, h, "Quick guide, your first audit in three missions, with real lines from a real run on example.com. "
                     "Mission 1, install: you paste 'Install the Organic Visibility Audit skill from this repository' "
                     "and the link; your AI replies checksum OK, signed build record OK, version 1.11.11 installed. "
                     "Mission 2, ask: you type 'Audit the organic visibility of https://example.com'; your AI replies "
                     "scripts first, zero AI tokens, PASS 17, WARN 10, FAIL 0. Mission 3, read and fix: WARN F041 no "
                     "meta description, WARN F107 sitemap.xml returns 404; every factor has a status, nothing is hidden. "
                     "Chat apps upload one zip instead of mission 1.", "".join(b), t, 3)


def main():
    for name, fn in [("story", story), ("glance", glance), ("install-paths", paths), ("audit-flow", flow), ("why", why)]:
        for theme, t in THEMES.items():
            p = ROOT / "assets" / f"card-{name}-{theme}.svg"
            p.write_text(fn(t), encoding="utf-8", newline="\n")
            print("wrote", p.relative_to(ROOT))


if __name__ == "__main__":
    main()
