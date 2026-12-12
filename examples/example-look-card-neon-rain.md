---
reavm: 1.0
id: 2026-12-12_neon-rain-walk_01
source: { kind: still, ref: "user screenshot, 720x960, appears synthetic", frames_analysed: 1 }
fidelity: { overall: 0.64, light: 0.6, tone: 0.7, colour: 0.85, camera: 0.45, atmosphere: 0.7 }
mode: single
parents: []
---

# LOOK CARD — neon rain walk

> A cool blue street at night, shot close on a subject who is separated from the background
> by focus alone. The background punches brighter than the face. Warm neon never touches skin.

## MEASURED
palette: `#050b12` 28% · `#182332` 22% · `#374154` 20% · `#8d6f72` 12% · `#1a7ec1` 9% · `#cad1d2` 9%
luminance: p1 0.006 · p50 0.187 · p95 0.789 · p99 0.983 · black 0.006 · highlight 0.789
grain σ 0.0101 · edge density 0.053 · warmth R:B 0.662 · mass centroid 0.50, 0.49

## FRAME
`3:4` portrait, 720×960 — small source, caps confidence — [SEEN]
sharp on the face plane only, background and foreground rain defocused; grain uniform σ 0.0101, no halation — [SEEN]

## GEOMETRY
deep city street, camera at subject height on the pavement — [INFERRED]
planes: rain specks (fore) → subject (1m) → pedestrians + shopfronts (5–12m) → traffic + signage (25m+) — [INFERRED]
horizon at subject chin height, street vanishing camera-left; depth via bokeh scale, not extinction — [SEEN]

## ASSETS
- subject, young woman, centre, turned to camera, ~45% of frame height — [SEEN] · transfers: yes
- black glossy rain jacket, water beaded, strong specular — [SEEN] · transfers: yes
- ivory turtleneck at collar — [SEEN] · transfers: yes
- cyan vertical shop sign, camera-left, blown to near-white — [SEEN] · transfers: yes
- red neon signage, upper-left, two patches — [SEEN] · transfers: yes
- bokeh traffic discs, camera-right, warm white, favours a vertical stack — [SEEN] · transfers: yes
- umbrella pedestrians ×4, left mid-ground, unresolved blobs — [SEEN] · transfers: yes
- wet asphalt with vertical colour return, strongest red bottom-left — [SEEN] · transfers: yes

## LIGHT
key: cool, soft-ish, camera-left front, ~eye height, no visible source in frame — [INFERRED]
fill: none identifiable; the shadow side of the face holds only ambient city bounce — [INFERRED]
ratio: low on the face, ~1:2 — she is well exposed — but ~1:8 against the right background — [INFERRED]
practicals: neon signage and traffic, all behind the subject — [SEEN]
shadows: soft under jaw and nose, no cast shadow anywhere — source is large or distant — [INFERRED]
speculars: beaded water catches one bright point per bead — proves the key is in front, not behind — [SEEN]

## TONE
black_point crushed, p1 0.006 — [INFERRED] · highlight clean to 0.789, then bokeh clips above 0.98 — [INFERRED]
split_tone: cool everywhere, no warm side — [SEEN] · flat mid contrast on the background, high local contrast on the face — [INFERRED]

## COLOUR
dominant temperature: cool, R:B 0.662, blue family holds 70% of frame — [INFERRED]
saturation: shadows 0.61 (this is where the colour lives), mids 0.45, highlights 0.21 (everything bright is desaturated) — [INFERRED]
accent: red neon and its floor return, camera-left, `#8d6f72` cluster at 12% — never illuminates the subject — [SEEN]

## CAMERA
height: eye level, level angle, no dutch; distance intimate, ~1m — [SEEN]
perspective: normal-to-compressed; background elements read larger than their true size — [INFERRED]
dof: shallow, sharp plane roughly 0.4m deep — [INFERRED] · focus locked on the near eye — [SEEN]
subject placement: dead centre, filling 45% of frame height — [SEEN]

## ATMOSPHERE
rain: active, visible as bright specks and short streaks, heaviest lower-right — [SEEN]
haze: low, background stays legible as colour rather than fog; no flare, no bloom, bokeh edges clean — [SEEN]
bounce: wet ground returns signage colour upward, red strongest — [SEEN]

## LINEAGE
modern night-street portraiture, shallow-focus, neon-as-colour-not-as-light — [INFERRED]

## ABSENCE
no warm light on skin — [SEEN] · no cast shadow on the ground from the subject — [SEEN] · no visible light source in frame — [SEEN] · no hard speculars outside the jacket — [SEEN]

## INVARIANTS
1. **Separation is by focus, not by brightness** — background bokeh reaches 0.983 while the face sits around 0.60. breaks into → a subject brighter than their background, which reads as pasted-on and immediately kills the depth
2. **Cool cast at R:B ~0.66 with warm accents quarantined to the background** — breaks into → teal-and-orange grading, and this becomes every other night shot ever made
3. **Saturation lives in the shadows (0.61) and dies in the highlights (0.21)** — breaks into → saturated neon and clipped coloured highlights, which reads as illustration rather than photography
4. **Beaded specular points on the coat, proving a front key** — breaks into → a dry-looking coat, and the subject stops being in the weather
5. **Subject dead centre at 45% of frame height** — breaks into → rule-of-thirds placement or a tighter crop, either of which changes the genre from portrait-in-a-world to a face

## OPEN
- The frame appears **synthetic**: the wet-ground reflections don't align with the signage above them, and the umbrella figures resolve into blobs. Light physics here is decorative, not real. Reproducing it will produce a *plausible* street, not a physically consistent one.
- 720×960 is below the confidence threshold for camera and material — focal compression and jacket roughness are best guesses.
- No visible key source: a real shoot would need an off-camera soft source at eye height, camera-left, ~2m.
