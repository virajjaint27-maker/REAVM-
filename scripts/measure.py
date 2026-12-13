#!/usr/bin/env python3
"""REAVM measuring instrument.

Measures a frame so the look card has a spine of real numbers instead of adjectives.
Deliberately refuses to invent a Kelvin figure from RGB -- it reports a measured R:B
warmth ratio and lets the description do the rest.

Usage:
    python3 measure.py frame.png
    python3 measure.py frames/*.png --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

K = 6
WORK = 240  # analysis downscale; photography is not needed to count colours


def load(path: Path) -> np.ndarray:
    with Image.open(path) as source:
        im = ImageOps.exif_transpose(source).copy()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (0, 0, 0, 255))
        im = Image.alpha_composite(bg, im)
    im = im.convert("RGB")
    w, h = im.size
    scale = WORK / max(w, h)
    if scale < 1:
        im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.LANCZOS)
    return np.asarray(im, dtype=np.float64) / 255.0


def luma(rgb: np.ndarray) -> np.ndarray:
    return rgb[..., 0] * 0.2126 + rgb[..., 1] * 0.7152 + rgb[..., 2] * 0.0722


def kmeans(pixels: np.ndarray, k: int = K, iters: int = 12) -> tuple[np.ndarray, np.ndarray]:
    """Plain numpy k-means, seeded for reproducibility."""
    flat = pixels.reshape(-1, 3)
    rng = np.random.default_rng(7)
    k = min(k, len(flat))
    centres = flat[rng.choice(len(flat), size=k, replace=False)].copy()
    for _ in range(iters):
        d = ((flat[:, None, :] - centres[None, :, :]) ** 2).sum(-1)
        label = d.argmin(1)
        for i in range(k):
            if (label == i).any():
                centres[i] = flat[label == i].mean(0)
    label = ((flat[:, None, :] - centres[None, :, :]) ** 2).sum(-1).argmin(1)
    counts = np.bincount(label, minlength=k) / len(flat)
    order = np.argsort(-counts)
    return centres[order], counts[order]


def grain_sigma(gray: np.ndarray) -> float:
    """High-frequency residual via MAD. Robust to real detail, sensitive to noise."""
    g = gray * 255.0
    blurred = (g + np.roll(g, 1, 0) + np.roll(g, -1, 0) + np.roll(g, 1, 1) + np.roll(g, -1, 1)) / 5.0
    resid = g - blurred
    return float(np.median(np.abs(resid - np.median(resid))) * 1.4826 / 255.0)


def gradients(gray: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Singleton dimensions have no spatial derivative, not an error."""
    return tuple(np.gradient(gray, axis=axis) if gray.shape[axis] > 1
                 else np.zeros_like(gray) for axis in (0, 1))


def edge_density(gray: np.ndarray) -> float:
    gy, gx = gradients(gray)
    return float(np.mean(np.hypot(gx, gy)))


def mass_centroid(gray: np.ndarray) -> tuple[float, float]:
    """Where visual weight sits -- edge energy weighted brightness."""
    gy, gx = gradients(gray)
    w = np.hypot(gx, gy) * (0.25 + gray)
    total = w.sum()
    if total <= 0:
        return 0.5, 0.5
    h, wid = gray.shape
    ys, xs = np.mgrid[0:h, 0:wid]
    return float((w * xs).sum() / total / max(wid - 1, 1)), float((w * ys).sum() / total / max(h - 1, 1))


def saturation_bands(rgb: np.ndarray) -> dict:
    mx = rgb.max(-1)
    mn = rgb.min(-1)
    sat = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    L = luma(rgb)
    out = {}
    for name, mask in (
        ("shadows", L < 0.33),
        ("mids", (L >= 0.33) & (L <= 0.66)),
        ("highlights", L > 0.66),
    ):
        out[name] = round(float(sat[mask].mean()), 3) if mask.any() else 0.0
    return out


def measure(path: Path) -> dict:
    rgb = load(path)
    flat = rgb.reshape(-1, 3)
    L = luma(rgb)
    centres, counts = kmeans(rgb)

    p = {f"p{q}": round(float(np.percentile(L, q)), 3) for q in (1, 5, 25, 50, 75, 95, 99)}
    cx, cy = mass_centroid(L)
    thirds = ("left" if cx < 1 / 3 else "right" if cx > 2 / 3 else "centre") + "/" + (
        "top" if cy < 1 / 3 else "bottom" if cy > 2 / 3 else "middle"
    )

    w, h, aspect = size_and_aspect(path)
    return {
        "file": str(path),
        "aspect": aspect,
        "size": f"{w}x{h}",
        "palette": [
            {"hex": "#%02x%02x%02x" % tuple(int(round(c * 255)) for c in centre),
             "coverage": round(float(cov), 3)}
            for centre, cov in zip(centres, counts)
        ],
        "luminance": p,
        "black_point": p["p1"],
        "highlight": p["p95"],
        "contrast_spread": round(p["p95"] - p["p5"], 3),
        "mean_luma": round(float(L.mean()), 3),
        "warmth_rb": round(float(flat[:, 0].mean() / max(flat[:, 2].mean(), 1e-6)), 3),
        "saturation": saturation_bands(rgb),
        "grain_sigma": round(grain_sigma(L), 4),
        "edge_density": round(edge_density(L), 4),
        "mass_centroid": {"x": round(cx, 3), "y": round(cy, 3), "thirds": thirds},
    }


def size_and_aspect(path: Path) -> tuple[int, int, str]:
    with Image.open(path) as im:
        w, h = ImageOps.exif_transpose(im).size
    from math import gcd
    g = gcd(w, h)
    return w, h, f"{w // g}:{h // g}"


def report(m: dict) -> str:
    pal = " · ".join(f"{c['hex']} {c['coverage'] * 100:.0f}%" for c in m["palette"])
    L = m["luminance"]
    return f"""  {m['file']}   {m['size']}   {m['aspect']}
  palette        {pal}
  luminance      p1 {L['p1']} · p5 {L['p5']} · p50 {L['p50']} · p95 {L['p95']} · p99 {L['p99']}
  contrast       spread {m['contrast_spread']} · black {m['black_point']} · highlight {m['highlight']}
  warmth R:B     {m['warmth_rb']}
  saturation     shadows {m['saturation']['shadows']} · mids {m['saturation']['mids']} · highs {m['saturation']['highlights']}
  grain sigma    {m['grain_sigma']}   edge density {m['edge_density']}
  mass centroid  {m['mass_centroid']['x']}, {m['mass_centroid']['y']}  ({m['mass_centroid']['thirds']})"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Measure a frame for a REAVM look card.")
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--json", action="store_true", help="emit JSON only")
    args = ap.parse_args()

    results = []
    failed = False
    for path in args.paths:
        if not path.exists():
            print(f"  ! cannot see {path} -- refusing to guess", file=sys.stderr)
            failed = True
            continue
        try:
            m = measure(path)
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            print(f"  ! cannot measure {path}: {exc}", file=sys.stderr)
            failed = True
            continue
        w, h, aspect = size_and_aspect(path)
        m["size"], m["aspect"] = f"{w}x{h}", aspect
        results.append(m)
        if not args.json:
            print(report(m))

    if args.json:
        print(json.dumps(results, indent=2))
    return 0 if results and not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
