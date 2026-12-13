#!/usr/bin/env python3
"""Turn a video file or a link into frames for REAVM.

Degrades loudly. If ffmpeg or yt-dlp is missing, or the link is blocked, this exits
non-zero and says so -- because a look card built from frames nobody actually saw is a lie.

Usage:
    python3 frames.py clip.mp4 --out frames/
    python3 frames.py "https://..." --out frames/ --fps 1 --limit 20
    python3 frames.py clip.mp4 --cuts        # scene-change candidate frames
"""

from __future__ import annotations

import argparse
import math
import tempfile
import shutil
import subprocess
import sys
from pathlib import Path


def need(binary: str) -> str:
    path = shutil.which(binary)
    if not path:
        print(
            f"  ! {binary} not found. Install it before running REAVM on video:\n"
            f"    ffmpeg:  https://ffmpeg.org/download.html\n"
            f"    yt-dlp:  pip install yt-dlp\n"
            f"  Refusing to analyse frames I cannot see. Ask for uploaded screenshots instead.",
            file=sys.stderr,
        )
        raise SystemExit(2)
    return path


def run(cmd: list[str]) -> None:
    print("  $", " ".join(cmd))
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"Refusing: media command failed: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc
    if proc.returncode != 0:
        print(proc.stderr.strip()[-800:], file=sys.stderr)
        raise SystemExit(proc.returncode)


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract frames for REAVM.")
    ap.add_argument("source", help="video file or URL")
    ap.add_argument("--out", type=Path, default=Path("frames"))
    ap.add_argument("--fps", type=float, default=1.0)
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--cuts", action="store_true", help="also grab scene-change candidates (not shot boundaries)")
    args = ap.parse_args()
    if not math.isfinite(args.fps) or args.fps <= 0:
        ap.error("--fps must be finite and positive")
    if args.limit <= 0:
        ap.error("--limit must be positive")
    if not args.source.startswith(("http://", "https://")):
        if not Path(args.source).is_file():
            print("Refusing: source is not a readable video file.", file=sys.stderr)
            return 2
        args.source = str(Path(args.source).resolve())
    args.out.mkdir(parents=True, exist_ok=True)
    # Publish only a successful run; stale output must never count as fresh evidence.
    with tempfile.TemporaryDirectory(prefix=".reavm-", dir=args.out) as staging:
        return extract(args, Path(staging))


def extract(args: argparse.Namespace, staging: Path) -> int:

    is_url = args.source.startswith(("http://", "https://"))
    target = args.source
    if is_url:
        ytdlp = need("yt-dlp")
        target = str(staging / "_source.mp4")
        run([ytdlp, "-f", "bv*[height<=1080]+ba/b", "--merge-output-format", "mp4",
             "-o", target, "--no-playlist", "--", args.source])

    ffmpeg = need("ffmpeg")
    run([ffmpeg, "-hide_banner", "-loglevel", "error", "-i", target,
         "-vf", f"fps={args.fps},scale=1280:-2",
         "-frames:v", str(args.limit), str(staging / "frame_%03d.png")])

    if args.cuts:
        scene = staging / "cuts"
        scene.mkdir(exist_ok=True)
        run([ffmpeg, "-hide_banner", "-loglevel", "error", "-i", target,
             "-vf", "select='gt(scene,0.35)',showinfo", "-vsync", "vfr",
             "-frames:v", str(args.limit), str(scene / "cut_%03d.png")])

    found = sorted(staging.glob("frame_*.png"))
    print(f"\n  {len(found)} frame(s) -> {args.out}")
    if not found:
        print("  ! no frames extracted. Do not analyse anything.", file=sys.stderr)
        return 1
    for old in args.out.glob("frame_*.png"):
        old.unlink()
    old_cuts = args.out / "cuts"
    if old_cuts.is_dir():
        for old in old_cuts.glob("cut_*.png"):
            old.unlink()
    for frame in found:
        frame.replace(args.out / frame.name)
    if args.cuts:
        old_cuts.mkdir(exist_ok=True)
        for frame in (staging / "cuts").glob("cut_*.png"):
            frame.replace(old_cuts / frame.name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
