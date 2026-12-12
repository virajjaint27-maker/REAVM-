#!/usr/bin/env python3
"""Build REAVM launch thumbnails: AI cinematic base + composited neon typography.

Why composite the type instead of letting the image model draw it: generated letterforms
gamble with legibility, and a garbled wordmark is the fastest way to look amateur. The base
image is AI; the typography is drawn here, so every letter is exact and the glow is
physically consistent across all three thumbnails.

Usage:  python3 assets/build_thumbnails.py
Output: assets/thumbnails/*.png  (1280x720, 16:9)
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
OUT = ROOT / "thumbnails"
W, H = 1280, 720

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
MONO = "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
MONO_B = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"

AMBER = (255, 176, 74)
CYAN = (96, 226, 255)
WHITE = (255, 250, 244)


def cover(path: Path, size: tuple[int, int]) -> Image.Image:
    """Resize + centre-crop to fill the frame without distortion."""
    im = Image.open(path).convert("RGB")
    tw, th = size
    scale = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x = (im.width - tw) // 2
    y = (im.height - th) // 2
    return im.crop((x, y, x + tw, y + th))


def vignette(im: Image.Image, strength: float = 0.55) -> Image.Image:
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w]
    nx = (xx - w / 2) / (w / 2)
    ny = (yy - h / 2) / (h / 2)
    r = np.sqrt(nx**2 + ny**2) / np.sqrt(2)
    mask = np.clip(1.0 - strength * (r**2.2), 0, 1)[..., None]
    return Image.fromarray((np.asarray(im, dtype=np.float64) * mask).astype("uint8"))


def add_light(a: np.ndarray, b: np.ndarray, amount: float = 1.0) -> np.ndarray:
    return np.clip(a.astype(np.float64) + b.astype(np.float64) * amount, 0, 255)


def neon(base: Image.Image, text: str, xy: tuple[int, int], size: int,
         core=WHITE, glow=AMBER, tracking: int = 0, reflection: bool = True) -> Image.Image:
    """Draw huge neon type: additive glow stack + chromatic fringe + optional wet reflection."""
    font = ImageFont.truetype(SANS, size)
    pad = size
    layer = Image.new("RGB", (W + pad * 2, H + pad * 2), (0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = xy[0] + pad, xy[1] + pad

    if tracking:
        cursor = x
        for ch in text:
            d.text((cursor, y), ch, font=font, fill=glow, stroke_width=2, stroke_fill=glow)
            cursor += d.textlength(ch, font=font) + tracking
    else:
        d.text((x, y), text, font=font, fill=glow, stroke_width=2, stroke_fill=glow)

    # glow stack: wide and faint -> tight and hot
    acc = np.zeros((H, W, 3), dtype=np.float64)
    for radius, amount in ((46, 0.46), (26, 0.62), (12, 0.76), (5, 0.86)):
        blurred = layer.filter(ImageFilter.GaussianBlur(radius)).crop((pad, pad, pad + W, pad + H))
        acc = add_light(acc, np.asarray(blurred), amount)

    # chromatic fringe: neon tubes fringe slightly, and it sells the "shot on a lens" feel
    r = Image.new("RGB", (W + pad * 2, H + pad * 2), (0, 0, 0))
    ImageDraw.Draw(r).text((x - 3, y), text, font=font, fill=(255, 60, 40), stroke_width=2,
                           stroke_fill=(255, 60, 40))
    b = Image.new("RGB", (W + pad * 2, H + pad * 2), (0, 0, 0))
    ImageDraw.Draw(b).text((x + 3, y), text, font=font, fill=(40, 120, 255), stroke_width=2,
                           stroke_fill=(40, 120, 255))
    for chan_src, amount in ((r, 0.10), (b, 0.10)):
        chan = chan_src.filter(ImageFilter.GaussianBlur(8)).crop((pad, pad, pad + W, pad + H))
        acc = add_light(acc, np.asarray(chan), amount)

    # hot core, drawn last so it stays crisp
    hot = Image.new("RGB", (W + pad * 2, H + pad * 2), (0, 0, 0))
    hd = ImageDraw.Draw(hot)
    if tracking:
        cursor = x
        for ch in text:
            hd.text((cursor, y), ch, font=font, fill=core, stroke_width=2, stroke_fill=core)
            cursor += hd.textlength(ch, font=font) + tracking
    else:
        hd.text((x, y), text, font=font, fill=core, stroke_width=2, stroke_fill=core)
    acc = add_light(acc, np.asarray(hot.crop((pad, pad, pad + W, pad + H))), 0.80)

    out = add_light(np.asarray(base, dtype=np.float64), acc, 1.0)

    if reflection:
        glow_only = np.clip(acc, 0, 255)
        flipped = np.flipud(glow_only)
        band = np.clip(np.linspace(0.55, 0.0, H), 0, 1)[:, None, None]
        out = add_light(out, np.flipud(flipped * band), 0.0)
        refl = Image.fromarray(np.clip(flipped * band, 0, 255).astype("uint8"))
        refl = refl.filter(ImageFilter.GaussianBlur(9))
        out = add_light(out, np.asarray(refl), 0.30)

    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"))


def text_block(im: Image.Image, lines: list[tuple[str, int, tuple[int, int, int], str, int]],
               origin: tuple[int, int]) -> None:
    """Small supporting typography: (text, size, colour, font_path, gap_after)."""
    d = ImageDraw.Draw(im)
    x, y = origin
    for txt, size, colour, font_path, gap in lines:
        d.text((x, y), txt, font=ImageFont.truetype(font_path, size), fill=colour)
        y += size + gap


def build(name: str, base_file: str, word: str, word_xy: tuple[int, int], word_size: int,
          glow, sub: str, sub_xy: tuple[int, int], tag: str, tag_xy: tuple[int, int],
          tracking: int = 0, reflection: bool = True, core=WHITE) -> None:
    base = vignette(cover(SRC / base_file, (W, H)))
    im = neon(base, word, word_xy, word_size, core=core, glow=glow, tracking=tracking,
              reflection=reflection)
    d = ImageDraw.Draw(im)
    d.text(sub_xy, sub, font=ImageFont.truetype(MONO, 27), fill=(226, 232, 238))
    d.text(tag_xy, tag, font=ImageFont.truetype(MONO_B, 17), fill=(232, 176, 106))
    # amber rule under the wordmark
    d.rectangle([word_xy[0], sub_xy[1] - 26, word_xy[0] + 232, sub_xy[1] - 24],
                fill=(232, 176, 106))
    im.save(OUT / f"{name}.jpg", quality=92, optimize=True)
    print(f"  wrote assets/thumbnails/{name}.jpg")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    SRC.mkdir(exist_ok=True)

    # 01 — the manifesto card
    build("01-reavm", "thumb_neon_raw.jpg", "REAVM", (150, 250), 224, AMBER,
          "reverse-engineer any look", (152, 520),
          "01 / THE LOOK CARD", (152, 96), core=(255, 240, 218))

    # 02 — the promise, in one number
    build("02-one-hour", "thumb_beam_raw.jpg", "1 HOUR", (96, 250), 218, AMBER,
          "not one hundred", (100, 520),
          "02 / THE PROMISE", (100, 96), core=(255, 240, 218))

    # 03 — the discipline
    build("03-measure", "thumb_void_raw.jpg", "MEASURE", (86, 238), 176, CYAN,
          "don't guess. measure.", (90, 470),
          "03 / THE METHOD", (90, 96), core=(226, 250, 255))

    print("\n  done — three 1280x720 thumbnails")


if __name__ == "__main__":
    main()
