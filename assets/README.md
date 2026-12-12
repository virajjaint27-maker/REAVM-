# Assets

Generated, not hand-placed. Rebuild anything here from source.

```
src/                 AI-generated cinematic bases (no text, no logos)
thumbnails/          1280x720 finished launch thumbnails
social-preview.png   1280x640 GitHub social preview
banner.svg           vector wordmark banner
logo.svg             repo avatar mark
build_thumbnails.py  composites typography + neon over the bases
```

## Why the type is composited

Image models gamble on letterforms. A garbled wordmark is the fastest way for a project to read
as amateur, so the bases are AI and the typography is drawn deterministically — every letter
exact, the glow stack identical across the set, and the neon reflection consistent with the
floor in each frame.

## Rebuild

```bash
python3 assets/build_thumbnails.py
```

Requires only `Pillow` and `numpy`. If you change a base image, keep the empty space where the
type lands: left third for `02`, centre-left for `01` and `03`.

## Palette

The neon is drawn from the project's own measured palette, not invented: amber `#e8b06a` for the
promise, cyan `#5fd0e8` for the method, and near-white cores tinted warm or cool to match.
