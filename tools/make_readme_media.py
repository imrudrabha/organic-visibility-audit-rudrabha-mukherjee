#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
"""Build the README pictures: an animated title picture and three short demo clips.

  python tools/make_readme_media.py [--out-dir assets]
  python tools/frame_clips.py            (then put the clips in the comic frame used by the README)

Writes
  hero.svg                  animated title picture (about 12 seconds, loops). It plays in the
                            browser; nothing runs on GitHub. People who ask for less motion
                            see the finished picture.
  demo-1-check-install.gif  check the download, then install (real output)
  demo-2-scan.gif           ask for an audit; the scripts collect the evidence (real output)
  demo-3-coverage.gif       how coverage is reported, then the closing card

Every command, number and output line comes from a real run of package 1.11.11 on
6 December 2026 (IST) against example.com, a domain reserved for examples. Long file names
are shortened with "…". The prompt line in clip 2 shows what a person types; the AI tool's
own replies are not shown. Needs Pillow; fonts: Segoe UI and Consolas on Windows,
DejaVu on Linux. The portrait in hero.svg is cut from
assets/organic-visibility-audit-by-rudrabha-mukherjee.png and is not under the open licences.
"""
import argparse
import base64
import io
import os

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- colours and fonts
BG = (10, 15, 28)
PANEL = (15, 22, 40)
EDGE = (34, 48, 74)
TEXT = (226, 232, 240)
SOFT = (168, 179, 199)
DIM = (100, 116, 139)
GOLD = (224, 164, 88)
GREEN = (91, 208, 143)
AMBER = (242, 181, 91)
BLUE = (122, 162, 247)
RED = (240, 113, 120)
TRACK = (30, 41, 59)


def font(names, size):
    for n in names:
        for base in ("C:/Windows/Fonts/", "/usr/share/fonts/truetype/dejavu/", ""):
            try:
                return ImageFont.truetype(base + n, size)
            except OSError:
                pass
    raise SystemExit(f"font not found: {names}")


MONO = font(["consola.ttf", "DejaVuSansMono.ttf"], 18)
MONO_B = font(["consolab.ttf", "DejaVuSansMono-Bold.ttf"], 18)
SANS = font(["segoeui.ttf", "DejaVuSans.ttf"], 17)
SANS_L = font(["segoeui.ttf", "DejaVuSans.ttf"], 20)
SEMI = font(["seguisb.ttf", "DejaVuSans-Bold.ttf"], 22)
SEMI_S = font(["seguisb.ttf", "DejaVuSans-Bold.ttf"], 16)
BIG = font(["seguisb.ttf", "DejaVuSans-Bold.ttf"], 44)
HUGE = font(["seguisb.ttf", "DejaVuSans-Bold.ttf"], 88)
NUM = font(["seguisb.ttf", "DejaVuSans-Bold.ttf"], 30)

W, H = 960, 540
FRAME_MS = 40
STATUS = {"PASS": GREEN, "WARN": AMBER, "FAIL": RED, "INFO": BLUE}
ZIP = "organic-visibility-audit-rudrabha-mukherjee-{}-v1.11.11.zip"

# ---------------------------------------------------------------- clip helpers


class Clip:
    """Frames for one GIF: a fixed header and a terminal panel whose lines grow."""

    def __init__(self, number, caption, note="Real output  ·  package 1.11.11  ·  example.com"):
        self.number, self.caption, self.note = number, caption, note
        self.frames = []  # (image, milliseconds)

    def base(self):
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        d.text((32, 34), self.number, font=SEMI, fill=GOLD, anchor="lm")
        d.text((70, 34), self.caption, font=SEMI, fill=TEXT, anchor="lm")
        d.text((W - 32, 35), self.note, font=SEMI_S, fill=DIM, anchor="rm")
        return im, d

    def add(self, im, ms):
        if self.frames and ms and self.frames[-1][0].tobytes() == im.tobytes():
            self.frames[-1] = (self.frames[-1][0], self.frames[-1][1] + ms)
        else:
            self.frames.append((im, ms))


class Terminal(Clip):
    TOP, LEFT, STEP = 98, 52, 26

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.lines = []  # (kind, text)

    def render(self, partial=None, caret=True):
        im, d = self.base()
        d.rounded_rectangle((24, 68, W - 24, H - 22), radius=14, fill=PANEL, outline=EDGE)
        rows = self.lines + ([partial] if partial else [])
        y = self.TOP
        for kind, text in rows:
            self.draw_line(d, y, kind, text)
            y += self.STEP + (6 if kind in ("cmd", "ask") else 0)
        if caret and partial:
            kind, text = partial
            x = self.LEFT + d.textlength(("$ " if kind == "cmd" else "› ") + text, font=MONO)
            d.rectangle((x + 2, y - self.STEP - 6 - 9, x + 11, y - self.STEP - 6 + 9), fill=GOLD)
        return im

    def draw_line(self, d, y, kind, text):
        x = self.LEFT
        if kind == "cmd":
            d.text((x, y), "$", font=MONO_B, fill=GOLD, anchor="lm")
            d.text((x + d.textlength("$ ", font=MONO), y), text, font=MONO, fill=TEXT, anchor="lm")
        elif kind == "ask":
            d.text((x, y), "›", font=MONO_B, fill=GOLD, anchor="lm")
            d.text((x + d.textlength("› ", font=MONO), y), text, font=MONO_B, fill=TEXT, anchor="lm")
            d.text((W - 52, y), "what you type in your AI tool", font=SEMI_S, fill=DIM, anchor="rm")
        elif kind == "row":
            fid, status, msg = text
            d.text((x + 16, y), fid, font=MONO, fill=DIM, anchor="lm")
            d.text((x + 78, y), status, font=MONO_B, fill=STATUS[status], anchor="lm")
            d.text((x + 146, y), msg, font=MONO, fill=TEXT, anchor="lm")
        elif kind == "sum":
            xx = x + 16
            for word, colour in text:
                d.text((xx, y), word, font=MONO_B, fill=colour, anchor="lm")
                xx += d.textlength(word, font=MONO_B)
        else:
            colour = {"out": SOFT, "ok": GREEN, "dim": DIM}[kind]
            if text.startswith("✓ "):  # drawn as lines: not every font has a tick mark
                d.line(((x + 17, y), (x + 21, y + 5), (x + 29, y - 6)), fill=colour, width=3, joint="curve")
                text = "  " + text[2:]
            d.text((x + 16, y), text, font=MONO, fill=colour, anchor="lm")

    def type(self, kind, text, cps=55):
        step = max(1, round(cps * FRAME_MS / 1000))
        for i in range(0, len(text) + 1, step):
            self.add(self.render((kind, text[:i])), FRAME_MS)
        self.add(self.render((kind, text)), 300)
        self.lines.append((kind, text))

    def show(self, kind, text, ms=160):
        self.lines.append((kind, text))
        self.add(self.render(), ms)

    def hold(self, ms):
        self.add(self.render(), ms)


def ease(t):
    return 1 - (1 - t) ** 3


# ---------------------------------------------------------------- the three clips


def clip_install():
    c = Terminal("01", "Check the download, then install")
    c.hold(500)
    c.type("cmd", "sha256sum -c --ignore-missing SHA256SUMS.txt")
    for name in ("chatgpt", "claude", "gemini-app", "gemini"):
        c.show("ok", ZIP.format(name) + ": OK", 120)
    c.hold(500)
    c.type("cmd", "gh attestation verify …-claude-v1.11.11.zip --repo imrudrabha/organic-…")
    c.show("out", "Loaded 1 attestation from GitHub API", 350)
    c.show("ok", "✓ Verification succeeded!", 250)
    c.show("dim", "Build workflow: .github/workflows/release.yml@refs/tags/v1.11.11", 600)
    c.type("cmd", "unzip -q …-claude-v1.11.11.zip -d ~/.claude/skills/")
    c.type("cmd", "python scripts/self_update.py status")
    c.show("out", "Skill version 1.11.11, released 2026-12-06 (0 days ago).", 200)
    c.show("ok", "Core files: match the fingerprint list shipped with this package.", 200)
    c.hold(3200)
    return c


def clip_scan():
    c = Terminal("02", "Ask for an audit. Scripts collect the evidence first")
    c.hold(400)
    c.type("ask", "Audit the organic visibility of https://example.com", cps=40)
    c.hold(400)
    c.type("cmd", "python scripts/coverage_check.py plan --have fetch --scope page")
    c.show("out", '{"tools_available": ["fetch", "html"], "runnable": 203, "blocked_count": 119}', 500)
    c.type("cmd", "python scripts/seo_scan.py --url https://example.com --crawl 1")
    c.show("dim", "scan.json: 59 results, read-only requests, no AI model in the scan", 300)
    for row in (("F138", "PASS", "status 200, final URL https://example.com"),
                ("F151", "PASS", "0 redirect hops"),
                ("F038", "PASS", 'title "Example Domain" (14 characters)'),
                ("F039", "WARN", "no H1 heading"),
                ("F041", "WARN", "no meta description"),
                ("F107", "WARN", "sitemap.xml returns 404"),
                ("F092", "PASS", "no search engine bots blocked")):
        c.show("row", row, 260)
    c.show("sum", (("PASS 17   ", GREEN), ("WARN 10   ", AMBER), ("FAIL 0   ", RED), ("INFO 32", BLUE)), 200)
    c.hold(3400)
    return c


def coverage_frame(c, p, lines_shown):
    im, d = c.base()
    d.rounded_rectangle((24, 68, W - 24, H - 22), radius=14, fill=PANEL, outline=EDGE)
    d.text((56, 178), "433", font=HUGE, fill=TEXT, anchor="ls")
    d.text((62, 214), "factors in the website catalogue,", font=SANS_L, fill=SOFT, anchor="ls")
    d.text((62, 240), "each one gets a status", font=SANS_L, fill=SOFT, anchor="ls")
    bars = (("Labelled", 59, 13.6, GOLD, "has a status"),
            ("Auto-checked", 27, 6.2, BLUE, "matched to scanner output"),
            ("Verified", 0, 0.0, GREEN, "backed by a dated source"))
    x0, x1 = 400, W - 60
    for i, (label, n, pct, colour, note) in enumerate(bars):
        t = max(0.0, min(1.0, p * 3 - i))
        k = ease(t)
        y = 130 + i * 62
        d.text((x0, y), label, font=SEMI_S, fill=TEXT, anchor="ls")
        d.text((x0 + 130, y), note, font=SANS, fill=DIM, anchor="ls")
        d.text((x1, y), f"{round(n * k)}  ·  {pct * k:.1f}%", font=SEMI_S, fill=colour, anchor="rs")
        d.rounded_rectangle((x0, y + 12, x1, y + 22), radius=5, fill=TRACK)
        width = (x1 - x0) * n / 433 * k
        if width >= 2:
            d.rounded_rectangle((x0, y + 12, x0 + width, y + 22), radius=5, fill=colour)
    d.line((60, 316, W - 60, 316), fill=EDGE, width=1)
    notes = ("A one-page, scripts-only pass on example.com.",
             "Verified needs a dated web source or a named file and date; the AI review adds them.",
             "The 374 factors not yet assessed are listed in the report, never hidden.",
             "The report may not say \u201ccomplete\u201d while gaps remain.")
    for j, s in enumerate(notes[:lines_shown]):
        d.text((60, 360 + j * 40), s, font=SANS_L, fill=TEXT if j else SOFT, anchor="ls")
    return im


def end_card():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((W // 2, 214), "Organic Visibility Audit", font=BIG, fill=TEXT, anchor="mm")
    d.text((W // 2, 262), "by Rudrabha Mukherjee", font=SEMI, fill=GOLD, anchor="mm")
    d.line((W // 2 - 160, 304, W // 2 + 160, 304), fill=EDGE, width=1)
    d.text((W // 2, 338), "Free and open source  ·  code Apache-2.0  ·  documents CC BY 4.0", font=SANS_L, fill=SOFT, anchor="mm")
    d.text((W // 2, 374), "github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee", font=SANS, fill=DIM, anchor="mm")
    return im


def clip_coverage():
    c = Clip("03", "Coverage is reported honestly")
    c.add(coverage_frame(c, 0, 0), 500)
    steps = 36
    for s in range(1, steps + 1):
        c.add(coverage_frame(c, s / steps, 0), FRAME_MS * 2)
    for n in range(1, 5):
        c.add(coverage_frame(c, 1, n), 1400 if n < 4 else 3200)
    c.add(end_card(), 3600)
    return c


# ---------------------------------------------------------------- GIF writer


def save_gif(clip, path):
    frames = [f for f, _ in clip.frames]
    sample = Image.new("RGB", (W, H * 3))
    for i, f in enumerate((frames[len(frames) // 3], frames[-2], frames[-1])):
        sample.paste(f, (0, H * i))
    pal = sample.quantize(colors=96, method=Image.Quantize.MEDIANCUT)
    out = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    out[0].save(path, save_all=True, append_images=out[1:], duration=[ms for _, ms in clip.frames],
                loop=0, optimize=True, disposal=1)


# ---------------------------------------------------------------- hero.svg


def portrait_data(repo):
    card = Image.open(os.path.join(repo, "assets", "organic-visibility-audit-by-rudrabha-mukherjee.png")).convert("RGB")
    crop = card.crop((850, 0, 1280, 640))
    buf = io.BytesIO()
    crop.save(buf, "JPEG", quality=82, optimize=True, progressive=True)
    return base64.b64encode(buf.getvalue()).decode()


def hero_svg(repo):
    T = 12  # seconds per loop
    rows = (("F138", "PASS", "Home page answers 200, no redirects"),
            ("F038", "PASS", "Title found: \u201cExample Domain\u201d"),
            ("F041", "WARN", "No meta description"),
            ("F107", "WARN", "sitemap.xml returns 404"),
            ("F092", "PASS", "Search engine bots are not blocked"))
    colour = {"PASS": "#5BD08F", "WARN": "#F2B55B"}

    def pct(t):
        return f"{t / T * 100:.1f}%"

    css = [
        "text{font-family:'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif}",
        ".m{font-family:Consolas,'SF Mono',Menlo,'DejaVu Sans Mono',monospace}",
        f".cover{{animation:type {T}s steps(26) infinite}}",
        f"@keyframes type{{0%,{pct(0.6)}{{transform:translateX(0)}}{pct(1.9)},100%{{transform:translateX(330px)}}}}",
        f".caret{{animation:caret {T}s linear infinite}}",
        f"@keyframes caret{{0%,{pct(0.6)}{{transform:translateX(0)}}{pct(1.9)},100%{{transform:translateX(330px)}}}}",
        ".blink{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}",
    ]
    for i in range(len(rows)):
        a, b = 2.3 + i * 0.55, 2.7 + i * 0.55
        css.append(f".r{i}{{opacity:0;animation:r{i} {T}s ease-out infinite}}"
                   f"@keyframes r{i}{{0%,{pct(a)}{{opacity:0;transform:translateY(8px)}}"
                   f"{pct(b)},{pct(11.2)}{{opacity:1;transform:translateY(0)}}100%{{opacity:0}}}}")
    css.append(f".sum{{opacity:0;animation:sum {T}s ease-out infinite}}"
               f"@keyframes sum{{0%,{pct(5.6)}{{opacity:0}}{pct(6.3)},{pct(11.2)}{{opacity:1}}100%{{opacity:0}}}}")
    css.append("@media (prefers-reduced-motion:reduce){.r0,.r1,.r2,.r3,.r4,.sum{animation:none;opacity:1}"
               ".cover,.caret{animation:none;transform:translateX(330px)}.blink{animation:none}}")

    body = []
    for i, (fid, status, msg) in enumerate(rows):
        y = 408 + i * 34
        body.append(f'<g class="r{i}"><text class="m" x="110" y="{y}" font-size="15" fill="#64748B">{fid}</text>'
                    f'<text class="m" x="166" y="{y}" font-size="15" font-weight="700" fill="{colour[status]}">{status}</text>'
                    f'<text x="226" y="{y}" font-size="17" fill="#E2E8F0">{msg}</text></g>')
    sums = (("PASS", "17", "#5BD08F"), ("WARN", "10", "#F2B55B"), ("FAIL", "0", "#F07178"), ("INFO", "32", "#7AA2F7"))
    summary = "".join(
        f'<text x="{110 + j * 128}" y="604" font-size="26" font-weight="600" fill="{c}">{n}</text>'
        f'<text class="m" x="{110 + j * 128 + (18 if len(n) == 1 else 34)}" y="604" font-size="13" fill="#94A3B8">{w}</text>'
        for j, (w, n, c) in enumerate(sums))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1280 640" width="1280" height="640" role="img" aria-labelledby="t d">
<title id="t">Organic Visibility Audit by Rudrabha Mukherjee</title>
<desc id="d">Animated title picture. An audit of example.com is typed; real scanner results appear one by one (three PASS, two WARN), then the totals PASS 17, WARN 10, FAIL 0, INFO 32 from a scripts-only pass. Portrait of Rudrabha Mukherjee on the right.</desc>
<style>{''.join(css)}</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A0F1C"/><stop offset="1" stop-color="#111A2E"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0D1424"/><stop offset="0.35" stop-color="#0D1424" stop-opacity="0"/></linearGradient>
<radialGradient id="glow" cx="0.18" cy="0.62" r="0.5"><stop offset="0" stop-color="#E0A458" stop-opacity="0.10"/><stop offset="1" stop-color="#E0A458" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1280" height="640" fill="url(#bg)"/>
<rect width="1280" height="640" fill="url(#glow)"/>
<image x="850" y="0" width="430" height="640" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{portrait_data(repo)}"/>
<rect x="850" y="0" width="430" height="640" fill="url(#fade)"/>
<text x="80" y="92" font-size="14" font-weight="600" letter-spacing="2.6" fill="#E0A458">FREE AND OPEN SOURCE SKILL  ·  CLAUDE  ·  CHATGPT  ·  GEMINI</text>
<text x="78" y="160" font-size="58" font-weight="700" fill="#F5F1EA">Organic Visibility Audit</text>
<text x="80" y="204" font-size="24" font-weight="600" fill="#E0A458">by Rudrabha Mukherjee</text>
<text x="80" y="246" font-size="20" fill="#A8B3C7">Evidence-based SEO, AEO and GEO checks for websites and YouTube.</text>
<rect x="80" y="282" width="700" height="342" rx="16" fill="#0F1628" stroke="#22304A"/>
<text class="m" x="110" y="330" font-size="18" fill="#E0A458">›</text>
<text class="m" x="132" y="330" font-size="18" fill="#E2E8F0">audit https://example.com</text>
<rect class="cover" x="130" y="310" width="340" height="28" fill="#0F1628"/>
<g class="caret"><rect class="blink" x="132" y="315" width="10" height="20" fill="#E0A458"/></g>
<line x1="110" y1="358" x2="750" y2="358" stroke="#1E293B"/>
<text class="m" x="110" y="380" font-size="12" letter-spacing="1.5" fill="#64748B">REAL SCANNER RESULTS · READ-ONLY · NO AI MODEL</text>
{''.join(body)}
<g class="sum"><line x1="110" y1="566" x2="750" y2="566" stroke="#1E293B"/>{summary}</g>
</svg>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="assets")
    a = ap.parse_args()
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(a.out_dir, "hero.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(hero_svg(repo))
    for name, make in (("demo-1-check-install.gif", clip_install), ("demo-2-scan.gif", clip_scan),
                       ("demo-3-coverage.gif", clip_coverage)):
        clip = make()
        path = os.path.join(a.out_dir, name)
        save_gif(clip, path)
        secs = sum(ms for _, ms in clip.frames) / 1000
        print(f"{path}: {len(clip.frames)} frames, {secs:.1f} s, {os.path.getsize(path) // 1024} KB")
    print(f"{os.path.join(a.out_dir, 'hero.svg')}: {os.path.getsize(os.path.join(a.out_dir, 'hero.svg')) // 1024} KB")


if __name__ == "__main__":
    main()
