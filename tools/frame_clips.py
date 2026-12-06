#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
"""Put the README clips inside the same comic-magazine frame as the guide pages.

Each clip gets a black masthead (title and a red tag), a thick ink border and a yellow caption strip.
The screens inside the clips are not changed. A framed clip carries the GIF comment "comic-frame",
so running this script twice does not frame a clip twice.

Run after tools/make_readme_media.py (which writes the unframed demo clips):
     python tools/frame_clips.py
Needs Pillow. Fonts: Impact and Bahnschrift (Windows); other systems fall back to DejaVu.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageSequence

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
MARK = b"comic-frame"
INK, PAPER, RED, YEL = (18, 18, 18), (255, 251, 240), (229, 56, 59), (255, 208, 0)

# file: (tag, caption strip)
CLIPS = {
    "demo-1-check-install.gif": ("CLIP 1", "CHECK THE DOWNLOAD, THEN INSTALL.  Real output, package 1.11.11, example.com"),
    "demo-2-scan.gif": ("CLIP 2", "ASK FOR AN AUDIT.  Real output, package 1.11.11, example.com"),
    "demo-3-coverage.gif": ("CLIP 3", "COVERAGE, COUNTED HONESTLY.  Real output, package 1.11.11"),
    "install-claude-code.gif": ("INSTALL", "AI CODING ASSISTANT.  Re-created screen, real steps"),
    "install-codex-cli.gif": ("INSTALL", "AI CODING ASSISTANT.  Re-created screen, real steps"),
    "install-gemini-cli.gif": ("INSTALL", "AI CODING ASSISTANT.  Re-created screen, real steps"),
    "install-chatgpt.gif": ("INSTALL", "AI CHAT APP.  Real screens, 6 December 2026"),
    "install-claude-app.gif": ("INSTALL", "AI CHAT APP.  Re-created screen, real steps"),
    "install-gemini-app.gif": ("INSTALL", "AI CHAT APP.  Real screens, 6 December 2026"),
}


def font(names, size):
    for n in names:
        for d in ("C:/Windows/Fonts/", "/usr/share/fonts/truetype/dejavu/", ""):
            try:
                return ImageFont.truetype(d + n, size)
            except OSError:
                continue
    return ImageFont.load_default()


def background(w, h, tag, caption):
    """The static frame: paper page, masthead, clip window (left empty), caption strip."""
    pad, mast, strip, border = 22, 64, 58, 7
    W, H = w + 2 * (pad + border), mast + pad + h + 2 * border + pad + strip
    bg = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(bg)
    big, small = font(["impact.ttf", "DejaVuSans-Bold.ttf"], 40), font(["bahnschrift.ttf", "DejaVuSans-Bold.ttf"], 22)
    d.rectangle([0, 0, W, mast], fill=INK)
    d.text((22, mast // 2), "ORGANIC VISIBILITY AUDIT", font=big, fill=YEL, anchor="lm")
    tw = d.textlength(tag, font=big)
    d.rectangle([W - tw - 58, 10, W - 18, mast - 10], fill=RED, outline=(255, 255, 255), width=3)
    d.text((W - 38 - tw / 2 - 0, mast // 2), tag, font=big, fill=(255, 255, 255), anchor="mm")
    x0, y0 = pad, mast + pad
    d.rectangle([x0, y0, x0 + w + 2 * border - 1, y0 + h + 2 * border - 1], fill=INK)
    d.rectangle([0, H - strip, W, H], fill=YEL)
    d.line([0, H - strip, W, H - strip], fill=INK, width=5)
    head, rest = caption.split(".  ", 1) if ".  " in caption else (caption, "")
    hx = 22 + d.textlength(head + ".", font=font(["impact.ttf", "DejaVuSans-Bold.ttf"], 30)) + 14
    d.text((22, H - strip // 2 + 2), head + ".", font=font(["impact.ttf", "DejaVuSans-Bold.ttf"], 30), fill=RED, anchor="lm")
    d.text((hx, H - strip // 2 + 2), rest, font=small, fill=INK, anchor="lm")
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=6)
    return bg, (x0 + border, y0 + border)


def frame(path, tag, caption):
    frames, durations = [], []
    bg = None
    with Image.open(path) as src:
        if src.info.get("comment") == MARK:
            print(f"{path.name}: already framed")
            return
        for f in ImageSequence.Iterator(src):
            rgb = f.convert("RGB")
            if bg is None:
                bg, at = background(rgb.width, rgb.height, tag, caption)
            page = bg.copy()
            page.paste(rgb, at)
            frames.append(page)
            durations.append(f.info.get("duration", 100))
    # One shared colour table (built from a sample of frames), so unchanged areas stay identical between frames
    # and the GIF stores only what changes.
    step = max(1, len(frames) // 12)
    sample = frames[::step]
    strip = Image.new("RGB", (frames[0].width, frames[0].height * len(sample)))
    for k, f in enumerate(sample):
        strip.paste(f, (0, k * f.height))
    table = strip.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = [f.quantize(palette=table, dither=Image.Dither.NONE) for f in frames]
    tmp = path.with_suffix(".tmp.gif")
    pal[0].save(tmp, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True, comment=MARK, disposal=1)
    tmp.replace(path)
    print(f"{path.name}: framed, {len(frames)} frames, {path.stat().st_size // 1024} KB")


def main():
    for name, (tag, caption) in CLIPS.items():
        frame(ASSETS / name, tag, caption)


if __name__ == "__main__":
    main()
