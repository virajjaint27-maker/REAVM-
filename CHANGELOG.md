# Changelog

All notable changes to REAVM. Format follows [Keep a Changelog](https://keepachangelog.com/),
versioning follows [SemVer](https://semver.org/).

## [1.0.0] — 2026-12-12

The first release. Everything below is the whole machine, not a preview.

### Added

- **The protocol** — eight stages: ingest → measure → read → tag → invariants → cast/stage →
  audit → emit, with the order enforced and the reasoning for the order written down.
- **The instrument** (`scripts/measure.py`) — palette with coverage, luminance percentiles,
  warmth R:B ratio, saturation split across bands, grain σ, edge density, edge-weighted mass
  centroid. Deliberately refuses to infer Kelvin from RGB.
- **The verify loop** (`scripts/compare.py`) — seven-axis drift detection between a render and
  its reference: palette ΔE, luminance, contrast, warmth, saturation, occupancy, key azimuth.
  Emits patches, not verdicts. Exit code 1 on drift, so CI can gate on it.
- **The linter** (`scripts/lint_card.py`) — a type-aware validator for cards, swap plans, delta
  cards and merge manifests. Enforces evidence tags, invariant quality, the 60-line cap,
  the 12-asset cap, `transfers:` flags, banned vocabulary and placeholder scrub.
- **Video layer set** (`references/motion.md`) — shot lists, cut rhythm, continuity checks,
  and an audio section that is honest about being `[GUESS]`.
- **Merge algebra** (`references/merge.md`) — `TRANSFER` / `HYBRID` / `SERIES`, per-slot
  `PICK` / `BLEND` / `UNION` / `CONFLICT`, and a rule against averaging conflicts into fog.
- **Failure library** (`references/failure-modes.md`) — what generators break, by look family,
  grounded in the single behaviour behind all of it.
- **Opening protocol** (`references/first-contact.md`) — the five-beat first message, three
  questions, one-question mode, and the blocked states.
- **Worked examples** — two look cards, a swap plan, a merge manifest with surfaced conflicts,
  and a full session transcript built on real measurements and a real compare run.
- **Self-check** (`scripts/selfcheck.sh`) — instrument, linter, verify loop and refusal paths,
  one command, `make check`.

### Known limits

- No compiled prompt output, by design. Model-agnostic means no self-render, so verification is
  a human-in-the-loop step rather than an automatic one.
- Focal length, film stock and camera brand are unrecoverable from a frame. REAVM says so
  instead of guessing, and caps fidelity on small sources.
- Audio is unmeasurable from pixels and is marked `[GUESS]` throughout.
- The video and link paths require `ffmpeg` (and `yt-dlp` for links) and refuse loudly without them.

## [Unreleased]

- Batch mode for a sequence of references into one style bible.
- `--json` output on the linter for editor integrations.
- Optional look-card gallery with a contribution guide.
