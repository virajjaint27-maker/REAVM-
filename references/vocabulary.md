# vocabulary — the controlled language of a look card

A spec that reproduces has words with one meaning. A spec that drifts is full of words
that each mean four things. This file is the difference.

**One rule above all:** every term must point at a physical cause, a measurement, or
something visible. If a word only describes how the frame makes *you* feel, it doesn't belong
in a spec.

---

## Banned outright

| banned | why | instead |
|---|---|---|
| `cinematic`, `filmic`, `movie-like` | means nothing, means six things | name the light, the ratio, the grade |
| `moody`, `dramatic`, `epic`, `stunning`, `aesthetic` | your reaction, not the frame | the cause: no fill, 1:12 ratio, crushed blacks |
| `8k`, `highly detailed`, `masterpiece`, `best quality` | generator incantation, no optical meaning | resolution is measured, not requested |
| `octane render`, `unreal engine`, `trending on artstation` | software brands, foreign dialect | describe the material and the light |
| any film stock (`Portra 400`, `Kodak 2383`) | unforgeable claim; not visible | grain sigma, halation, black point |
| any lens or body (`Cooke S4`, `Arri Alexa`, `35mm f/1.4`) | unforgeable claim; not visible | `perspective: compressed`, `dof: shallow` |
| `bokeh` as a whole sentence | hides the aperture, distance and background | "background 20m back, out of focus, soft-edged circles" |

**Exception:** the text is legible inside the frame. Then it's `[SEEN]` and you quote it.

---

## Light

**Direction** (camera-relative, always): `camera-left`, `camera-right`, `top`, `below`,
`behind subject`, `backlight`, `three-quarter left`, plus an elevation in degrees or plain
words — `low, ~10° above floor`, `high, steep`.

**Quality:** `hard` (edge crisp, transition shorter than the subject) · `soft` (edge
graduated, source large relative to subject) · `diffuse` (no discernible edge at all).

**Ratio:** written as `1:N`. If no fill exists say **`no fill`**, which is stronger and more
useful than `1:20`.

**Named configurations** — use these instead of adjectives:

- `single hard source, no fill` — one light, black shadows, high drama
- `key + ambient bounce` — secondary source from what the floor or wall reflects
- `window light, large, soft` — diffuse source, gradual falloff, wrap on cheek/brow
- `practical only` — all light comes from objects inside the frame (lamps, screens, signs)
- `backlit with haze` — source behind subject, visible beam, silhouette read

---

## Tone

`crushed blacks` (p1 at 0.00–0.02) · `lifted blacks` (p1 above ~0.04, milky) ·
`clean blacks` (0.02–0.04) · `clipped highlights` · `soft shoulder` · `hard shoulder` ·
`split tone: warm highs / cool shadows` (or the inverse) · `flat, no grade` (measurably
narrow contrast spread).

---

## Colour

`one family` (one hue dominates, 40%+ coverage) · `complementary` (two opposing families) ·
`triadic, muted` · `accent note` (one saturated element against a desaturated field) ·
`monochrome` · `warm-neutral` / `cool-neutral` (R:B close to 1) ·
`shadow-coloured` (saturation is higher in shadows — name it, it's a real signature).

Always pair a colour word with the measured hex and coverage. "Teal" alone is a guess;
`#1c2b2a at 22%` is a fact.

---

## Camera

**Perspective, never focal length:** `wide` (near objects large, strong convergence) ·
`normal` · `compressed` (planes stacked, background large relative to subject).
**Height:** `ground level` · `waist` · `eye` · `above eye` · `overhead`.
**Angle:** `level` · `low looking up` · `high looking down` · `dutch N°`.
**Distance:** `intimate` · `medium` · `full environment` (subject is a small part of the world).
**Focus:** `deep`, everything sharp · `mid`, subject sharp, background softening ·
`shallow`, only a plane sharp · `rack` (video).

---

## Atmosphere

`haze` (light diffuses, distant values lift) · `dust` (visible particles, beams read as solid) ·
`smoke` (volume with shape) · `fog` (extinction, layered depth) · `rain` (streaks, wet speculars) ·
`veiling glare` (low-contrast wash from a bright source in frame) · `bloom` (bright areas bleeding) ·
`halation` (red-orange spread around highlights, an emulsion behaviour).

---

## Materials

`matte` (no specular shape) · `satin` (broad soft highlight) · `specular` (tight bright
highlight) · `wet` (mirror-like, reflects scene geometry) · `rough-cast` · `polished`.
Material is inferred from **highlight shape and size**, never from knowing what the object is.

---

## Phrasing patterns that work

```
<field>: <value> — <evidence or cause> — [TAG] · transfers: yes|no
```

Good: `key: low sun, camera-left, ~15° above floor, hard-edged — [SEEN] · transfers: yes`
Bad: `lighting: dramatic golden hour, cinematic — [GUESS]`

Good: `black_point: crushed, p1 0.010 — [INFERRED] · transfers: yes`
Bad: `black_point: deep blacks` — no number, no evidence, no tag.

---

## The three-word test

Read your line out loud. If you could have written it without looking at this particular
frame — if it would fit a thousand other images — delete it. Specificity is the whole product.
