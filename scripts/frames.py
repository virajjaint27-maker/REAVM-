#!/usr/bin/env python3
"""Turn a video file or a link into frames for REAVM.

Degrades loudly. If ffmpeg or yt-dlp is missing, or the link is blocked, this exits
non-zero and says so -- because a look card built from frames nobody actually saw is a lie.

Usage:
    python3 frames.py clip.mp4 --out frames/
    python3 frames.py "https://..." --out frames/ --fps 1 --limit 20
    python3 frames.py clip.mp4 --cuts        # first/last frame of every shot
"""

from __future__ import annotations

import argparse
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
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stderr.strip()[-800:], file=sys.stderr)
        raise SystemExit(proc.returncode)


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract frames for REAVM.")
    ap.add_argument("source", help="video file or URL")
    ap.add_argument("--out", type=Path, default=Path("frames"))
    ap.add_argument("--fps", type=float, default=1.0)
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--cuts", action="store_true", help="also grab first/last frame of each shot")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    is_url = args.source.startswith(("http://", "https://"))
    target = args.source
    if is_url:
        ytdlp = need("yt-dlp")
        target = str(args.out / "_source.mp4")
        run([ytdlp, "-f", "bv*[height<=1080]+ba/b", "--merge-output-format", "mp4",
             "-o", target, args.source])

    ffmpeg = need("ffmpeg")
    run([ffmpeg, "-hide_banner", "-loglevel", "error", "-i", target,
         "-vf", f"fps={args.fps},scale=1280:-2",
         "-frames:v", str(args.limit), str(args.out / "frame_%03d.png")])

    if args.cuts:
        scene = args.out / "cuts"
        scene.mkdir(exist_ok=True)
        run([ffmpeg, "-hide_banner", "-loglevel", "error", "-i", target,
             "-vf", "select='gt(scene,0.35)',showinfo", "-vsync", "vfr",
             str(scene / "cut_%03d.png")])

    found = sorted(args.out.glob("frame_*.png"))
    print(f"\n  {len(found)} frame(s) -> {args.out}")
    if not found:
        print("  ! no frames extracted. Do not analyse anything.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
