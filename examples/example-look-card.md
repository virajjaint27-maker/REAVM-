---
reavm: 1.0
id: 2026-12-12_hangar-beams_01
source: { kind: still, ref: "reference frame (public, Pinterest)", frames_analysed: 1 }
fidelity: { overall: 0.78, light: 0.9, tone: 0.75, colour: 0.8, camera: 0.5, atmosphere: 0.7 }
mode: single
parents: []
---

# LOOK CARD — the hangar beams

> One low sun enters through a wall of gridded windows and arrives as a row of hard
> parallel beams. Nothing else lights the room. The world is black; the light does all
> the work.

## MEASURED
palette: `#060d0b` 48% · `#1c1f16` 24% · `#453f27` 9% · `#776947` 7% · `#ab976e` 7% · `#dad1b0` 5%
luminance: p1 0.010 · p50 0.086 · p95 0.694 · p99 0.886 · black 0.010 · highlight 0.694
grain σ 0.0047 · edge density 0.043 · warmth R:B 1.325 · mass centroid 0.33, 0.42

## FRAME
`2.39:1` · crisp at the beams, soft toward the ceiling — [SEEN] · grain fine, sigma 0.005 — [INFERRED] · dof deep, near-to-far in focus — [SEEN]

## GEOMETRY
huge single volume, heavy ceiling plane lost in dark — [SEEN]
planes: wet concrete floor (foreground) → vehicles + figure (mid) → window wall + far black (background) — [SEEN]
horizon/high line sits ~35% from top; floor occupies the bottom 45% — [INFERRED]
depth via scale gradient and total atmospheric extinction in the far right — [SEEN]

## ASSETS
- window bank ×1 — entire left wall, steel sash, tall gridded panes — [SEEN] · transfers: yes
- pickup/SUV ×1 — left foreground rear-quarter, dark, spare wheel on tailgate — [SEEN] · transfers: yes
- classic sedan ×1 — centre-right, low fastback roofline, side-on — [SEEN] · transfers: yes
- lone figure ×1 — dead centre, standing, dark clothing, small — [SEEN] · transfers: yes
background: graffiti, pipework and structural columns, read as texture not objects — [SEEN]

## LIGHT
key: low sun through the windows, camera-left, ~15° above floor line, hard-edged — [SEEN]
fill: none exists. Right side of frame receives zero direct light — [SEEN]
ratio: ~1:12, black floor, nothing recovers the shadow side — [INFERRED]
practicals: none visible in frame, all light is exterior — [SEEN]
shadows: long, hard, parallel to the beams, thrown right-to-left across the floor — [SEEN]
speculars: bright streaks on the polished floor, aligned with the beam direction — [SEEN]

## TONE
black_point crushed, p1 at 0.01 — [INFERRED] · highlight soft shoulder, rolling off before 0.9 — [INFERRED]
gamma mid-low, most of the frame sits under 0.09 — [INFERRED] · split_tone: warm highlights, green-black shadows — [SEEN]

## COLOUR
dominant temperature: warm in the beams, cool-green everywhere else, R:B 1.325 — [INFERRED]
saturation: shadows 0.51 (distinctly green, not neutral), mids 0.39, highlights 0.22 (desaturated) — [INFERRED]
accent: one warm gold note — the lit floor patch between the vehicles — [SEEN]

## CAMERA
height: low, roughly at the top of the car roofs, looking slightly up into the light — [SEEN]
distance: far, full environment, human is not the subject — [SEEN]
angle: level, dead straight, no dutch — [SEEN]
perspective: compressed on the far wall, wide at the floor — [INFERRED]

## ATMOSPHERE
haze: heavy, thickens mid-frame, this is what makes the beams visible at all — [SEEN]
particles: dust suspended in the beams — [SEEN]
bounce: floor sheen throws a weak warm lift back under the vehicles — [INFERRED]
artifacts: mild bloom around the brightest panes, no flare, no vignette — [SEEN]

## LINEAGE
available-light industrial realism — hard sun, silhouetted subject, dust as a character — [INFERRED]

## ABSENCE
no fill light on the right — [SEEN] · no overhead sources, ceiling unlit — [SEEN] · no colour beyond gold and green-black — [SEEN] · no sky visible, windows blown to white — [SEEN]

## INVARIANTS
1. **Light arrives as discrete gridded beams, not as a wash** — breaks into → soft directional glow, and the frame dies immediately
2. **Zero fill: everything on the right reads silhouette first, detail never** — breaks into → exposed detail on the shadow side, which flattens the drama
3. **Long specular streaks on the floor, parallel to the beams** — breaks into → matte floor, loses the wet-industrial read
4. **Shadows are green-black, not blue, not neutral** — breaks into → teal-and-orange grade, which is a different film
5. **The human occupies under 10% of frame height** — breaks into → subject-dominant framing, and the world stops dwarfing them

## OPEN
- Distance and focal feel are inferred from convergence only; a 240p read cannot separate a long lens from a crop.
- Grain is measured after JPEG compression, so the true film σ is likely a touch higher.
