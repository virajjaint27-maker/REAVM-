# schema — the fields of a look card

Every line in a card is `field: value — [TAG] · transfers: yes|no`.

- `[SEEN]` — visible in the frame
- `[INFERRED]` — derived from measurement or physical reasoning
- `[GUESS]` — plausible but unverifiable

Hard bans: film stocks, lens/camera/software brands, and generator-slop tokens
(`8k`, `hyperrealistic`, `cinematic masterpiece`, `trending on artstation`, `octane`).
Exception: the text is legible in the frame — then it's `[SEEN]` and quoted.

## 0 · FRAME (let's be precise about the container)

| field | allowed values |
|---|---|
| `aspect` | measured ratio, e.g. `2.39:1` |
| `sharpness` | `tack` · `crisp` · `soft` · `mushy` + where |
| `grain` | `none` · `fine` · `medium` · `heavy`, measured sigma |
| `dof` | `deep` · `medium` · `shallow` + what's sharp vs not |
| `perspective_feel` | `wide` · `normal` · `compressed` (from convergence, never a mm figure) |

## 1 · GEOMETRY — the space

- `space`: what kind of volume, how deep, what encloses it
- `planes`: foreground / mid / background, and what sits on each
- `horizon`: height in frame, tilt
- `depth_cues`: scale gradient, occlusion, atmospheric falloff

## 2 · ASSETS — what's there

Max **12 primary** + one line of `background: summarised`. Position, count, material.
Format: `- crate ×3 — floor-left, mid-ground, rough sawn timber — [SEEN] · transfers: yes`
A specific face, a legible logo, a distinctive building are `transfers: no`.

## 3 · LIGHT — this is where most cards are wrong

| field | notes |
|---|---|
| `key` | direction as camera-relative angle + height, `hard`/`soft` |
| `fill` | present/absent, direction, relative strength |
| `ratio` | estimated key:fill, e.g. `1:6` |
| `kelvin_estimate` | only if evidence supports it; otherwise omit |
| `practicals` | visible sources inside frame |
| `shadows` | direction, edge quality, length relative to subject |
| `speculars` | where highlights land, and what they prove about surface roughness |

Shadow direction is the single best physical fingerprint of a light source. Get it right.

## 4 · TONE — curves, not adjectives

`lift` · `gamma` · `gain` · `black_point` (`crushed` / `clean` / `lifted`) ·
`highlight_rolloff` (`clipped` / `soft` / `shoulder`) · `split_tone` (which way and how hard).
Serve the measured numbers from `measure.py`; describe what they look like.

## 5 · COLOUR

- `palette`: top colours as hex + coverage %, from measurement
- `dominant_temperature`: warm/cool by measured R:B ratio — not a Kelvin claim
- `saturation_by_band`: shadows / mids / highlights, each `low` / `mid` / `high`
- `accent`: is there one saturated note, and where

## 6 · CAMERA

- `height`: low / eye / high, and what that does to the subject
- `distance`: where the camera sits relative to the action
- `angle`: level / dutch / overhead
- `motion` (video): `static` · `push` · `pull` · `track` · `handheld` · `crane`, with speed
- `focus_behaviour` (video): locked, hunts, rack

## 7 · ATMOSPHERE

`haze` (relative density, where it thickens) · `particles` (dust/rain/smoke/snow) ·
`bounce` (what's reflecting light into the subject) · `artifacts` (flare, bloom, veiling glare, vignette).

## 8 · LINEAGE

Two or three nearest *look* references in words. Describes the family, never claims the source:
`high-contrast available-light realism, hard sun, handheld` — `[INFERRED]`.

## 9 · ABSENCE — free money, everyone forgets it

What is deliberately not there. This section compiles directly into negative prompts,
and it's often what makes a frame feel like *that* frame:
`no fill on the north wall — [SEEN]` · `no people — [SEEN]`.

## Cast vs stage

**STAGE** = must stay or the look dies: light, tone, colour, camera, space, atmosphere.
**CAST** = the swappable subject: person, wardrobe, product, vehicle.

Then the part everyone misses — **hidden stage**: stage that exists only because of the cast.
Find these four every time:

1. `shadow` — whose, how long, falling where
2. `reflection` — on what surface, how distorted
3. `silhouette_edge` — rim light or separation that depends on that body's shape
4. `occupancy` — how much of the frame the subject fills, and the negative space left around them

Hidden stage goes in the swap plan, not the card. Swapping the cast without re-deriving
these four is why "same look, different character" turns flat.

## Video-only additions

- `shots[]`: `index · in–out timecode · size · camera motion · subject motion`
- `cut_rhythm`: average shot length, hard vs soft cuts
- `continuity`: what must not drift across cuts (grade, light direction, wardrobe)
- `sound`: ambience bed · spot effects · dynamic range. Atmosphere is half audio and
  none of it is in the frame — flag it as `[GUESS]` unless audio was actually available.
