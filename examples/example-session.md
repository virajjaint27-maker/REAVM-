# A full REAVM session

*Simulated transcript. Every number in it is a real measurement from the fixture image
`test/neon_rain_walk.png`, and the compare output below is a real run of `compare.py` on a
deliberately drifted render. Nothing here is invented.*

The creator is making a six-shot teaser for a small clothing label. They have a reference
they're obsessed with and no idea how to rebuild it.

---

## Turn 1 — the drop

**USER**

> ok so this is the look i want for the teaser. full video vibe. can you give me the prompt
> for this, like everything in it so i can recreate it
>
> *[attaches `neon_rain_walk.png` — 720×960 portrait]*

**REAVM**

Before I describe anything, one flag: **720×960 is small.** That caps how confident I can be
about camera and materials — I'll score those honestly and not pretend otherwise. Second
flag, and it matters more: this frame looks **synthetic**. The wet-ground reflections don't
line up with the signage above them, and the umbrella figures resolve into blobs. So its
lighting is decorative, not physically consistent. I'll rebuild the *look*, not the physics,
and I'll tell you where that will bite you.

Measuring first.

```bash
$ python3 scripts/measure.py neon_rain_walk.png

  palette        #050b12 28% · #182332 22% · #374154 20% · #8d6f72 12% · #1a7ec1 9% · #cad1d2 9%
  luminance      p1 0.006 · p5 0.016 · p50 0.187 · p95 0.789 · p99 0.983
  contrast       spread 0.773 · black 0.006 · highlight 0.789
  warmth R:B     0.662
  saturation     shadows 0.608 · mids 0.454 · highs 0.208
  grain sigma    0.0101   edge density 0.0529
  mass centroid  0.502, 0.493  (centre/middle)
```

Three things in there are already doing the work, before I've written a word of description:

- **R:B 0.662.** This is a *cool* frame. Strongly. Any warm version of this is a different image.
- **Saturation 0.61 in shadows, 0.21 in highlights.** The colour lives in the dark and dies in
  the bright. That's the opposite of most night portraits, and it's probably why this one
  grabbed you.
- **p99 0.983 vs p50 0.187.** The background highlights are far brighter than the middle of
  the frame — which means the subject is *not* the brightest thing in her own shot.

Three questions, and only these three:

1. What are you making, and what are you feeding it into?
2. Exact reproduction, or this look onto your own content?
3. Who's your character?

I'm not going to ask you what the atmosphere is or what you think the environment should be.
The frame already knows all of that. You'd only be guessing.

---

## Turn 2 — the recipe

**USER**

> 6-shot teaser for my label, feeding into Veo and Kling. Look onto my own model — she's
> 5'7", bobbed hair, we're shooting a waterproof shell. Not the same girl.

**REAVM**

Good — that's a `TRANSFER`. Stage comes across, cast gets replaced. Reading the frame now.

Here's the thing that took the longest and matters most. Look at the numbers again: her face
sits around 0.60 luminance, but the bokeh behind her head hits 0.983. **She isn't separated
from the background by brightness — she's separated by focus.** Nearly everyone who tries to
recreate this image will light the subject brighter than the background, and it will look
pasted-on and cheap, and they'll never know why. That's invariant #1.

Card. First pass came out at 64 lines and my own linter rejected it:

```
$ python3 scripts/lint_card.py card.md
  FAIL  (1 issue)
    - length: 64 non-blank body lines, cap is 60 — cut, don't add
```

So I cut, rather than shipping you a card you'd skim. Second pass:

```
$ python3 scripts/lint_card.py card.md
  PASS  structure, tags, invariants, length and vocabulary all clean
```

---

### The card — `2026-12-12_neon-rain-walk_01`

**LOOK CARD — neon rain walk**

> A cool blue street at night, shot close on a subject who is separated from the background
> by focus alone. The background punches brighter than the face. Warm neon never touches skin.

**MEASURED** — as above. Palette, percentiles, warmth, saturation bands, grain.

**FRAME** — 3:4 portrait; sharp on the face plane only, everything else defocused; grain
uniform at σ 0.0101, no halation.

**GEOMETRY** — four depth planes: rain specks, subject at 1m, pedestrians and shopfronts at
5–12m, traffic and signage at 25m+. Horizon at chin height, street vanishing camera-left.
Depth reads through *bokeh scale*, not atmospheric haze.

**ASSETS** — subject (45% of frame height, centred, turned to camera) · black glossy rain
jacket, water beaded, strong specular · ivory turtleneck · cyan vertical shop sign, blown
near-white · red neon, two patches upper-left · warm white bokeh discs camera-right ·
umbrella pedestrians ×4, unresolved · wet asphalt returning colour, red strongest bottom-left.

**LIGHT** — cool key, soft-ish, camera-left front, eye height, **no visible source in
frame** → must be an off-camera street lamp. Fill: none identifiable. Ratio ~1:2 on the face,
~1:8 against the right background. Shadows soft under jaw and nose, no cast shadow anywhere —
the source is large or distant. Beaded water catches one bright point per bead, which proves
the key is in front of her and not behind.

**TONE** — blacks crushed to p1 0.006; highlights clean to 0.789, then the bokeh clips above
0.98. Cool everywhere. No warm side.

**COLOUR** — cool, R:B 0.662, blue family holds ~70% of the frame. Saturation 0.61 shadows /
0.45 mids / 0.21 highlights. Accent: red neon and its floor return, 12% coverage, and it
never illuminates her.

**CAMERA** — eye level, level angle, intimate (~1m), normal-to-compressed perspective. Shallow
focus, sharp plane about 0.4m deep, locked on the near eye.

**ATMOSPHERE** — active rain as bright specks and short streaks, heaviest lower-right. Low
haze; no flare, no bloom, clean bokeh edges. Ground returns signage colour upward.

**ABSENCE** — no warm light on skin · no cast shadow from the subject on the ground · no
visible light source · no hard speculars anywhere except the jacket.

### INVARIANTS

1. **Separation is by focus, not brightness** — background bokeh hits 0.983 while the face
   sits near 0.60. *Breaks into →* a subject brighter than her background: pasted-on, depth dead.
2. **Cool cast at R:B ≈ 0.66, warm quarantined to the background** — *breaks into →*
   teal-and-orange, which is every other night shot ever made.
3. **Saturation lives in shadow (0.61) and dies in highlight (0.21)** — *breaks into →*
   saturated neon and coloured highlights: reads as illustration, not photography.
4. **Beaded speculars proving a front key** — *breaks into →* a dry-looking coat, and she
   stops being in the weather.
5. **Dead centre at 45% of frame height** — *breaks into →* thirds placement or a tighter
   crop; either one changes the genre from portrait-in-a-world to a face.

**Fidelity:** overall 0.64 · colour 0.85 · atmosphere 0.7 · tone 0.7 · light 0.6 · **camera 0.45.**

I'm not going to give you a focal length. It isn't in the pixels. Anything you read that says
"85mm f/1.4" was guessed, and a guessed number you trust is worse than no number.

### The swap plan — your shell, her street

**Locked:** the key direction and softness; the cool cast; crushed blacks; the shallow plane;
eye-level, dead-centre framing.

**Replace:** the woman, the ivory turtleneck for your shell. Keep the bokeh and the signage —
they carry the depth and the colour.

**Hidden stage** — the four things that exist *because of* her and will not survive the swap
on their own:

1. **Shadow** — there is none on the ground. Don't add one. A street lamp at eye height behind
   camera throws nothing forward; if your render grows a shadow, the source has moved.
2. **Reflection** — the ground returns signage colour, not her. She has no reflection in frame.
   Reflecting her is the fastest way to break this.
3. **Silhouette edge** — there's no rim light. She's separated by focus, not by an edge light.
   Rim her and you've quietly rewritten invariant #1.
4. **Occupancy** — dead centre, 45% of frame height. A 5'7" subject in a shell will read
   *wider* than her in a fitted coat. Hold the height and let the width go; if you reframe to
   compensate, you lose invariant #5.

**Relight brief:** cool soft key, camera-left, eye height, ~2m, no fill, no rim. Highlights
on the shell must stay within ±0.03 of `#cad1d2`. No warm light except the neon behind her.

**Watch out:** generators add warmth, add fill, add a ground shadow, and saturate the
highlights. All four of those break a numbered invariant on this card, which is how you'll
know it happened.

Render it and bring it back. I'll compare it to the source and patch what drifted.

---

## Turn 3 — the render comes back wrong

**USER**

> ok i rendered 6 shots. something's off, it looks like a catalog photo? like the vibe is
> gone. here's shot 2
>
> *[attaches `render_v1.png`]*

**REAVM**

Let's not guess. Measuring.

```bash
$ python3 scripts/compare.py render_v1.png --source neon_rain_walk.png

  axis               delta   state
  --------------------------------
  palette          14.500     WARN
  luminance         0.067     WARN
  contrast          0.107     WARN
  warmth            0.415    DRIFT
  saturation        0.351    DRIFT
  occupancy         0.005     PASS
  key_azimuth       1.735°     PASS

  palette, worst offenders first:
    source #050b12 (28%) -> render #252325   dE 11.5
    source #374154 (20%) -> render #355a77   dE 13.2
    source #cad1d2 (9%)  -> render #e8b79d   dE 27.3

  measured side by side
    p50        source 0.187   render 0.254
    warmth     source 0.662   render 1.077
    grain      source 0.0101  render 0.0085
```

There it is, and it's specific. **Your whites went from `#cad1d2` (cool, blue-grey) to
`#e8b79d` (warm peach)** — dE 27.3. That is invariant #2 broken, exactly as predicted. Warmth
went 0.662 → 1.077: your frame is warm now, which means it's the other night shot everyone
makes. And your highlights got *saturated* instead of staying dead — a 0.35 shift in the
band. That's invariant #3.

That's why it reads like a catalog photo: catalog photography is warm, evenly lit, and
saturated in the highlights. You got all three.

Nothing else drifted. Your framing and light direction are perfect — 1.7° off. Don't touch
those.

**Patch, don't rewrite:**

```diff
  card v1.0 -> v1.1
+ colour.dominant_temperature: hard ceiling — render must hold R:B ≤ 0.75
+ colour.highlights: anything above p90 stays within ±0.03 of #cad1d2 — no warmth in highlights, ever
+ tone.split_tone: no warm side. Warm exists ONLY in the neon accent and the ground return
+ invariant #2: promoted to carry the number (0.66) so it can't be argued with
```

Re-render with those four lines added and bring it back. I expect warmth to land under 0.75
and the highlight dE to collapse.

---

## Turn 4 — "I want it warmer though"

**USER**

> ok that fixed it. but honestly i want a bit more of that red, like this other reference is
> so much warmer and i love it. can we merge them
>
> *[attaches `red_diner_ref.jpg`]*

**REAVM**

Yes — and this is a `HYBRID`, so before I merge anything, every slot declares which parent
owns it. And one conflict needs saying out loud.

```text
merge: A(neon-rain-walk) + B(red-diner) -> C    mode: HYBRID
light.key          PICK  A    cool soft, camera-left, eye height, no fill
light.ratio        PICK  A    1:2 on face, 1:8 to background
tone.*             PICK  A    crushed blacks, cool, no warm side
colour.palette     BLEND 70/30 A/B    B contributes its red presence, A keeps the cool base
colour.accent      PICK  B    stronger, and larger in frame
camera.*           PICK  A
atmosphere         PICK  A    rain, low haze
conflicts          1
```

**The conflict:** B's warmth is *ambient* — it washes the whole frame and lands on skin. A's
warmth is *quarantined* — red in the background, never on the subject. Those are incompatible.
Blend them and you get the teal-and-orange you already rejected in turn 3.

So the merge keeps A's rule and spends B's intensity **only where A allows it**: more red in
the signage, more red in the ground return, larger red areas — and still zero warm light on
skin. Invariant #2 survives with its number intact.

If what you actually want is warm light on the subject, that's not a merge, that's a
different look. Say the word and I'll build you a second card from B alone. Two looks, one
teaser, alternating — that's a better idea than a blend anyway.

---

## Turn 5 — what you end up owning

**REAVM**

You now have `neon-rain-walk_01` as a file. It's yours permanently, and it isn't a prompt —
prompts rot when models update, a measured description of a frame doesn't. Next time you want
this look on a different scene, different character, different label:

> *"use neon-rain-walk_01 on this new shot"*

No 100 hours. No guessing. The card already knows the light, the ratio, the quarantined warm,
the five things that must not break, and the four hidden-stage items your new subject will
drag in with her.

Trade cards, not prompts.
