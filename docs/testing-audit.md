# REAVM reliability audit

## What this skill is

REAVM is an agent instruction set plus four Python CLI helpers, not a trained image model
or renderer. It turns supplied pixels into measurements, an evidence-labelled interpretation,
a compact look card, and a cast-transfer plan. Its feedback loop compares a returned render
with the source and helps a human patch the specification. The interpretation and physical
contradiction audit remain agent/human responsibilities.

## Reproducible validation

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
make check
make lint
```

`make check` measures all supplied JPEG/PNG/WebP fixtures, validates examples, rejects all
unfinished templates, checks identity and injected drift using parsed JSON, checks missing
media refusal, and runs 20 deterministic unittest tests. No added test dependency is needed.

## Fixed failure classes

- Tiny images: palette sampling and gradients crashed on fewer than six pixels or singleton
  dimensions. They now produce finite measurements and compare cleanly with themselves.
- EXIF orientation: reported dimensions and spatial measurements now use displayed orientation.
- Measurement input errors: corrupt media fails without a traceback; partial batch failures
  no longer report overall success while retaining valid JSON for readable inputs.
- Palette comparison: nearest-colour matching ignored coverage entirely. Greedy transport
  now accounts for both source and render colour mass, detecting reversed proportions.
- Verification gaps: aspect ratio and grain residual now have machine-readable checks;
  luminance checks all three measured percentiles rather than only the median.
- Misleading success/advice: comparison output no longer equates statistical acceptance with
  proven visual fidelity; incorrect advice about increased contrast was corrected.
- Document validation: transfer cards no longer bypass card checks as merge manifests;
  malformed/negative/non-finite fidelity scores fail instead of crashing or escaping checks;
  missing assets, guessed invariants, invalid modes, and unfinished swap/delta templates fail.
- Frontmatter: delimiters inside quoted strings no longer prematurely end the header;
  source filenames are not scanned as banned descriptive prose. A legitimate zero body
  measurement is no longer treated as an unfinished placeholder.
- Video extraction: validates finite positive rates and limits, checks local sources early,
  stages output so stale frames cannot masquerade as newly extracted evidence, replaces
  managed frames only after success, limits scene candidates, and bounds subprocess runtime.
  Download arguments disable playlist expansion and terminate options before the URL.
- Self-check: validates JSON/state rather than confusing a Python crash (exit 1) with drift;
  does not print identity success after failure; covers all image extensions and templates.
- Instructions: removed an unverified fidelity promise, qualified percentile/clipping claims,
  corrected wet/rough surface reasoning, and explained sampling and measurement limits.

## Evidence and remaining limits

The regression suite has passed, as has the complete updated self-check on the supplied
fixtures with Python 3.11, NumPy 2.4.6 and Pillow 13.0.0. Video output lifecycle is tested
with mocked media commands. FFmpeg and yt-dlp are not installed in this environment, so
real extraction, downloads, codec failures and external-service access are **not verified**.
No external media was downloaded and no generator was used to claim a successful rebuild.

The linter is deliberately a lightweight flat-frontmatter/Markdown validator, not a full
YAML parser or semantic proof. It cannot resolve card IDs against a collection, verify
pixel evidence, detect every contradictory sentence, or guarantee that all hidden-stage
items were actually re-derived. Structural table/quote and synthesis exemptions require
manual evidence review. A hybrid manifest is not itself a validated final look card.

Statistical acceptance is not perceptual equivalence: a rearranged scene can share colour,
histogram and centroid. Thresholds are heuristics, not calibrated on a labelled benchmark.
Greedy palette transport is coverage-aware but not an optimal transport solver. Grain and
light direction are proxies confounded by image content. The tool does not inspect audio,
recover a camera model, or automatically include every shot or the end of a long video.

Next meaningful acceptance test: collect diverse held-out reference/render pairs with
human layer-level ratings; measure missed drift and false alarms, then calibrate thresholds.
For video, run integration tests against real short, long, rotated, multi-shot and audio-only
clips on a machine with FFmpeg. Those are prerequisites to stronger quality claims, not
reasons to call the current implementation perfect.
