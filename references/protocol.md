# protocol — how to actually run the eight stages

The order is not a preference. Each layer explains the next: light explains shadow, shadow
explains form, form explains what the object must be made of. Read out of order and you
will confabulate.

---

## 1 · INGEST

**Photo or screenshot:** straight in. Note the pixel dimensions immediately — they set the
fidelity ceiling.

**Video:** sample ~1 frame per second, up to 20 frames. The extraction script samples
only the start of the clip and does not guarantee shot coverage. Inspect and supplement
the samples manually. Always include: first frame, last
frame, and one frame from each visually distinct shot. Pick the *key frame* — the one that
best represents the look — and say which one it is. The card describes the key frame;
the shot list describes the rest.

**Link:** `python3 scripts/frames.py "<url>" --out frames/`. If it exits non-zero, stop and
ask for uploaded screenshots. Never analyse a link you didn't successfully extract from.

**Before anything else**, answer silently: *how many pixels do I actually have?* Under 480px
on the long edge caps every fidelity score at 0.5.

---

## 2 · MEASURE

```bash
python3 scripts/measure.py keyframe.png
```

You now have: palette with coverage percentages, luminance percentiles (p1/p5/p25/p50/p75/p95/p99),
black point, highlight, contrast spread, warmth as R:B ratio, saturation split across
shadows/mids/highlights, grain sigma, edge density, and mass centroid position on a thirds grid.

**How to read it before you write a word:**

- **p50 under ~0.10** → the frame is mostly black. Anything you say must survive that.
  "Bright and airy" is now a contradiction, not an opinion.
- **p95 well under 0.85** → at least 95% of samples lie below that level.
  The brightest 5% can still clip; inspect p99 and the actual highlight pixels before
  claiming held highlights or a soft shoulder.
- **Saturation higher in shadows than highlights** → the shadows are carrying the colour.
  This is the most commonly missed measurement, and it's usually the signature of the look.
- **Warmth R:B above ~1.5** → distinctly warm overall. Below ~1.1 → neutral to cool.
  Do **not** convert this to a Kelvin figure. You cannot recover Kelvin from an RGB image;
  claiming otherwise is exactly the fake precision this skill exists to kill.
- **Coverage 40%+ on one colour** → that colour *is* the look. It goes in the invariants.
- **Edge density very low (< 0.02)** → soft or empty frame; high (> 0.06) → busy, textured,
  or wearing heavy grain.

Write the MEASURED block verbatim from the tool. Never round it into prose.

---

## 3 · READ — the sweep

Sweep the frame **twice**, in two different orders, and write only after both.

**Pass A — brightest to darkest.** Find the brightest region, then the darkest, then the
second brightest. Ask of each: *why is it that value?* Every value in a photograph is a
decision. The answer names your light sources.

**Pass B — near to far.** Foreground mass, mid-ground subject, background. Ask: *what
occludes what, and what does that prove about distance?*

Then and only then, walk the layers in schema order.

### Layer prompts that actually produce evidence

- **FRAME** — where is it sharp, where does it fall off, is the grain uniform or heavier in
  the shadows (a shadow-grain gradient means pushed exposure or a fast stock, not a clean digital frame)?
- **GEOMETRY** — how many distinct depth planes? Count them, don't wave at them. What is the
  horizon height, and what does that imply about camera height?
- **ASSETS** — count, position, material. Material is the field people skip and then can't
  reproduce: is that surface matte, satin, or specular? You can tell from the highlight shape.
- **LIGHT** — direction first, then quality (hard/soft), then ratio, then colour. Direction
  comes from shadows, never from where the frame "feels" lit. Trace two shadows to their
  vanishing point and you have the source.
- **TONE** — where does the histogram get crushed, where does it shoulder? Is the black
  genuinely black or lifted to grey? Lifted blacks are a deliberate look, not a mistake.
- **COLOUR** — is the palette one family with one accent, or genuinely multi-hue? Where does
  the accent sit, and can you see it in the measured coverage?
- **CAMERA** — height, distance, angle, then perspective compression. Never a focal length.
- **ATMOSPHERE** — is there anything between the lens and the subject? Haze, dust, rain,
  smoke. If light beams are visible, something is in in the air — name it, it's load-bearing.
- **LINEAGE** — the look's family in words: "available-light realism, hard sun, handheld".
  A family, never a claimed source.
- **ABSENCE** — what a reasonable person would expect in this scene and doesn't get.
  Empty walls, no signage, no sky. Free information, and it compiles straight into negatives.

---

## 4 · TAG AND WORDS

Every line gets `[SEEN]`, `[INFERRED]` or `[GUESS]`, plus `transfers: yes|no` where the field
describes something swappable. Vocabulary is controlled: `references/vocabulary.md`.

**The adjective test.** Any adjective must be anchored to a physical cause or a measurement.
"Warm" passes only with a number behind it. "Moody" fails — it describes your reaction, not
the frame. Rewrite it or delete it.

---

## 5 · WRITING INVARIANTS

This is the most valuable section of the card and the one humans cannot write for themselves.
Invariants are the shortest possible list of things that, if broken, mean this is no longer
this image.

**How to find them:**

1. Take the highest-coverage palette colour. If it's over ~35%, it's probably invariant.
2. Take the light's direction and edge quality. Almost always invariant.
3. Take the ratio. If the frame has no fill, that's invariant — and it's the one people break.
4. Take the most unusual measured number. The odd one is usually the signature.
5. Take scale — how much of the frame the subject occupies. Frequently invariant and never
   noticed, because it's about proportion, not content.

**Then stress-test each one.** Ask: *if I changed only this, would the frame still be
recognisably the same look?* If yes, it's not an invariant — cut it. Three real invariants
beat six soft ones.

**Format, mandatory:**

```
1. **<what must hold>** — breaks into → <what you'd see instead, concretely>
```

The "breaks into" half is the useful half. It tells a creator what a failure looks like
before they spend an hour generating one.

---

## 6 · CAST VERSUS STAGE

**STAGE** — must stay or the look dies: light, tone, colour, camera, space, atmosphere.
**CAST** — the swappable subject: person, wardrobe, product, vehicle.

Then the part everyone misses. **Hidden stage**: stage that exists only *because of* the cast.
Check all four, every time:

1. **shadow** — whose, how long, falling where
2. **reflection** — on what surface, how distorted, how much of the body
3. **silhouette edge** — rim or separation that depends on that body's shape
4. **occupancy** — how much of the frame the subject fills, and the negative space left around them

Hidden stage goes in the swap plan, not the card. Swapping a subject without re-deriving
these four is precisely why "same look, different character" comes out flat and pasted.

---

## 7 · AUDIT AND LINT

```bash
python3 references/../scripts/lint_card.py card.md      # structure, tags, length, bans
```

Then walk `references/audit.md` — seven contradiction checks and two honesty checks. Fix
silently. Never ship a known contradiction with a disclaimer; that's the same lie as a
`[GUESS]` dressed as `[SEEN]`.

---

## 8 · EMIT

Output exactly two files:

1. **Look card** from `templates/look-card.md`, ≤60 body lines.
2. **Swap plan** from `templates/swap-plan.md`.

Then say, in plain language, the thing the whole skill exists for:

> Here's the recipe. When you render, bring it back and I'll compare it against the source
> and patch what drifted.

### Fidelity scoring guide

| score | evidence you'd need |
|---|---|
| 0.9–1.0 | full-resolution frame, clear shadows, measurable palette |
| 0.7–0.89 | decent resolution, some ambiguity in camera or material |
| 0.5–0.69 | small image, soft, or compressed; direction is clear but detail isn't |
| under 0.5 | don't emit a confident card — emit and cap, and say why |

Score per layer, never one global number pretending to be five.
