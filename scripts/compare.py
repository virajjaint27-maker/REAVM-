#!/usr/bin/env python3
"""REAVM verify loop: diff a render against the reference it was built from.

The skill can't render, so it can't self-verify. This is the closure: bring the render
back, measure the drift, patch the card. Cards get patched, never replaced.

Usage:
    python3 compare.py render.png --source reference.png
    python3 compare.py render.png --source reference.png --json

Exit codes: 0 = within tolerance, 1 = drift found, 2 = bad input.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from measure import edge_density, grain_sigma, kmeans, load, luma, mass_centroid  # noqa: E402

# tolerance bands: (pass, warn) -- past warn is DRIFT
TOL = {
    "palette": (10.0, 18.0),      # mean weighted deltaE (CIE76)
    "luminance": (0.05, 0.12),    # absolute percentile delta
    "contrast": (0.06, 0.14),
    "warmth": (0.15, 0.30),
    "saturation": (0.08, 0.16),
    "occupancy": (0.08, 0.16),    # normalised centroid distance
    "key_azimuth": (25.0, 45.0),  # degrees
}


def srgb_to_lab(rgb: np.ndarray) -> np.ndarray:
    """rgb 0-1 -> CIE Lab (D65). Enough for palette distance."""
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    m = np.array([[0.4124, 0.3576, 0.1805],
                  [0.2126, 0.7152, 0.0722],
                  [0.0193, 0.1192, 0.9505]])
    xyz = lin @ m.T
    white = np.array([0.95047, 1.0, 1.08883])
    t = xyz / white
    f = np.where(t > 0.008856, np.cbrt(t), 7.787 * t + 16 / 116)
    L = 116 * f[:, 1] - 16
    a = 500 * (f[:, 0] - f[:, 1])
    b = 200 * (f[:, 1] - f[:, 2])
    return np.stack([L, a, b], -1)


def palette_distance(src_rgb: np.ndarray, ren_rgb: np.ndarray) -> tuple[float, list]:
    s_c, s_n = kmeans(src_rgb)
    r_c, r_n = kmeans(ren_rgb)
    s_lab, r_lab = srgb_to_lab(s_c), srgb_to_lab(r_c)
    # Transport colour mass, not just nearest centres: proportions matter.
    distances = np.sqrt(((s_lab[:, None, :] - r_lab[None, :, :]) ** 2).sum(-1))
    remaining_s, remaining_r = s_n.copy(), r_n.copy()
    total, rows = 0.0, []
    for index in np.argsort(distances, axis=None):
        i, j = np.unravel_index(index, distances.shape)
        amount = min(remaining_s[i], remaining_r[j])
        if amount <= 0:
            continue
        remaining_s[i] -= amount
        remaining_r[j] -= amount
        total += float(distances[i, j] * amount)
        rows.append({
            "source_hex": "#%02x%02x%02x" % tuple(int(round(c * 255)) for c in s_c[i]),
            "nearest_render_hex": "#%02x%02x%02x" % tuple(int(round(c * 255)) for c in r_c[j]),
            "deltaE": round(float(distances[i, j]), 1),
            "coverage": round(float(amount), 3),
        })
    rows.sort(key=lambda r: -r["coverage"] * r["deltaE"])
    return round(total, 1), rows


def detect(rgb: np.ndarray) -> dict:
    L = luma(rgb)
    flat = rgb.reshape(-1, 3)
    p = {f"p{q}": float(np.percentile(L, q)) for q in (5, 50, 95)}

    # key-direction proxy: where does the frame's brightest 2% sit relative to centre?
    thr = np.percentile(L, 98)
    ys, xs = np.nonzero(L >= thr)
    h, w = L.shape
    cx = xs.mean() / max(w - 1, 1)
    cy = ys.mean() / max(h - 1, 1)
    azimuth = float(np.degrees(np.arctan2(-(cy - 0.5), cx - 0.5)))

    # occupancy proxy: edge-weighted mass centroid
    mx, my = mass_centroid(L)

    mx_c = rgb.max(-1); mn_c = rgb.min(-1)
    sat = np.where(mx_c > 1e-6, (mx_c - mn_c) / np.maximum(mx_c, 1e-6), 0.0)
    bands = {}
    for name, mask in (("shadows", L < 0.33), ("mids", (L >= 0.33) & (L <= 0.66)), ("highlights", L > 0.66)):
        bands[name] = float(sat[mask].mean()) if mask.any() else 0.0

    return {
        "p": p,
        "contrast": p["p95"] - p["p5"],
        "warmth": float(flat[:, 0].mean() / max(flat[:, 2].mean(), 1e-6)),
        "saturation": bands,
        "grain": grain_sigma(L),
        "edges": edge_density(L),
        "centroid": (mx, my),
        "azimuth": azimuth,
        "aspect": w / h,
    }


def verdict(name: str, delta: float, band: tuple[float, float]) -> str:
    return "PASS" if delta <= band[0] else ("WARN" if delta <= band[1] else "DRIFT")


def main() -> int:
    ap = argparse.ArgumentParser(description="Compare a render against its REAVM reference.")
    ap.add_argument("render", type=Path)
    ap.add_argument("--source", type=Path, required=True, help="the reference frame the card was built from")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    for p in (args.render, args.source):
        if not p.exists():
            print(f"  ! cannot read {p}", file=sys.stderr)
            return 2

    try:
        s_rgb, r_rgb = load(args.source), load(args.render)
    except (OSError, ValueError) as exc:
        print(f"  ! cannot decode input: {exc}", file=sys.stderr)
        return 2
    s, r = detect(s_rgb), detect(r_rgb)
    dE, palette_rows = palette_distance(s_rgb, r_rgb)

    checks = {
        "aspect": (abs(r["aspect"] / s["aspect"] - 1), (0.02, 0.05)),
        "grain": (abs(r["grain"] - s["grain"]), (0.01, 0.025)),
        "palette": (dE, TOL["palette"]),
        "luminance": (max(abs(r["p"][q] - s["p"][q]) for q in s["p"]), TOL["luminance"]),
        "contrast": (abs(r["contrast"] - s["contrast"]), TOL["contrast"]),
        "warmth": (abs(r["warmth"] - s["warmth"]), TOL["warmth"]),
        "saturation": (max(abs(r["saturation"][k] - s["saturation"][k]) for k in s["saturation"]), TOL["saturation"]),
        "occupancy": (float(np.hypot(r["centroid"][0] - s["centroid"][0], r["centroid"][1] - s["centroid"][1])), TOL["occupancy"]),
        "key_azimuth": (abs((r["azimuth"] - s["azimuth"] + 180) % 360 - 180), TOL["key_azimuth"]),
    }
    states = {k: verdict(k, v[0], v[1]) for k, v in checks.items()}
    drift = [k for k, st in states.items() if st == "DRIFT"]

    if args.json:
        print(json.dumps({
            "drift": drift,
            "checks": {k: {"delta": round(v[0], 4), "state": states[k]} for k, v in checks.items()},
            "palette": palette_rows,
            "source": {k: v for k, v in s.items() if k != "p"},
            "render": {k: v for k, v in r.items() if k != "p"},
        }, indent=2))
        return 1 if drift else 0

    print(f"\n  REAVM compare")
    print(f"  source  {args.source}")
    print(f"  render  {args.render}")
    if abs(s["aspect"] - r["aspect"]) > 0.05:
        print(f"  ! aspect differs ({s['aspect']:.2f} vs {r['aspect']:.2f}) — reframe before trusting the rest")

    print(f"\n  {'axis':14} {'delta':>9} {'state':>7}")
    print(f"  {'-' * 32}")
    for name, (delta, band) in checks.items():
        unit = "°" if name == "key_azimuth" else ""
        print(f"  {name:14} {delta:>8.3f}{unit:1} {states[name]:>7}")

    print(f"\n  palette, worst offenders first:")
    for row in palette_rows[:3]:
        print(f"    source {row['source_hex']} ({row['coverage'] * 100:.0f}%) "
              f"-> render {row['nearest_render_hex']}   dE {row['deltaE']}")

    print(f"\n  measured side by side")
    print(f"    p50        source {s['p']['p50']:.3f}   render {r['p']['p50']:.3f}")
    print(f"    p95        source {s['p']['p95']:.3f}   render {r['p']['p95']:.3f}")
    print(f"    warmth     source {s['warmth']:.3f}   render {r['warmth']:.3f}")
    print(f"    grain      source {s['grain']:.4f}  render {r['grain']:.4f}")
    print(f"    key azim   source {s['azimuth']:+.0f}°   render {r['azimuth']:+.0f}°")
    print(f"    centroid   source {s['centroid'][0]:.2f},{s['centroid'][1]:.2f}   "
          f"render {r['centroid'][0]:.2f},{r['centroid'][1]:.2f}")

    if drift:
        print(f"\n  DRIFT — patch the card, don't rewrite it:")
        patches = {
            "aspect": "restore the reference aspect ratio before comparing composition",
            "grain": "texture residual changed: inspect noise, compression and detail before adjusting grain",
            "palette": "colour family moved: restate the measured hex + coverage in ## COLOUR and name the accent explicitly",
            "luminance": ("render is brighter -> restore crushed blacks / darker gamma" if r["p"]["p50"] > s["p"]["p50"]
                          else "render is darker -> lift mid-tone gamma, the light is being under-served"),
            "contrast": ("contrast compressed: hard shadows went soft" if r["contrast"] < s["contrast"]
                         else "contrast pushed: check for darker shadows or brighter highlights"),
            "warmth": ("render cooled -> restate highlight warmth in ## TONE" if r["warmth"] < s["warmth"]
                       else "render warmed -> restate the shadow colour in ## COLOUR"),
            "saturation": "saturation band moved: check whether shadows or highlights are carrying the colour",
            "occupancy": "composition weight moved: revisit camera distance and how much frame the subject fills",
            "key_azimuth": "the KEY DIRECTION has moved — re-read the shadows, and make invariant #1 explicit about which side the light is on",
        }
        for k in drift:
            print(f"    - {k}: {patches[k]}")
        print(f"\n  {len(drift)} axis/axes out of tolerance. Patch, re-render, compare again.")
    else:
        print(f"\n  No DRIFT detected by these proxies; WARN axes still need review. This is not visual proof.")

    print()
    return 1 if drift else 0


if __name__ == "__main__":
    raise SystemExit(main())
