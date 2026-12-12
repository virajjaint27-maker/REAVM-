# motion — the video layer set

Video is not a long photograph. A still card describes a look; a video card describes a
look that **survives time**, which means pacing, continuity and sound are part of the spec.

Three passes beyond the still workflow: shot list, rhythm + continuity, audio.

---

## 1 · Frame budget

- ~1 frame per second, **max 20 frames**. Never pretend you watched a 4-minute clip because
  you saw 20 stills — say "18 frames sampled," and put it in the frontmatter.
- Always sample: the first frame, the last frame, and one from each visually distinct shot.
- Pick a **key frame** and name it (`frame_004.png`). The look card describes that frame.
  The shot list covers the rest.
- **Measure the key frame, and at least two others** — luminance drift across the clip is
  a continuity fact you can only get by comparing measurements.

---

## 2 · Shot list

One row per shot. Timecodes in seconds.

```
| # | in–out | size | camera | subject | notes |
| 1 | 0.0–3.2 | wide, full environment | static | enters frame left | dust visible in beams |
| 2 | 3.2–5.8 | medium | slow push | walks right-to-left | shadow rakes the wall |
```

**Size vocabulary:** `extreme wide` · `wide, full environment` · `full` · `medium` ·
`close` · `extreme close` · `insert` (an object, no face).

**Camera vocabulary** (never "dynamic movement"):
`static` · `push in` (toward) · `pull out` · `track` (moves with subject) · `pan` ·
`tilt` · `crane up/down` · `handheld` (name the shake character: drift, jitter, breathing) ·
`orbit` · `whip`. Add speed: `slow`, `medium`, `fast`.

**Subject motion:** what moves, in which direction, how fast relative to frame height per
second. "Walks left to right, crosses frame in ~2s" is spec. "Dynamic action" is not.

---

## 3 · Cut rhythm

- **Average shot length** — total duration ÷ shot count. Say it as a number.
- **Cut style:** hard cuts, soft cuts, dissolves (and how many), match cuts (name what matches).
- **Rhythm shape:** even, accelerating, decelerating, or pulsing. One sentence, grounded
  in the shot lengths you listed — not a mood claim.
- **Holds:** any shot that breaks the established rhythm. Name it; it's usually intentional
  and therefore part of the look.

---

## 4 · Continuity — what must not drift

The list of things that, if they change between cuts, break the world:

- grade (same curve, same black point across shots — check measured p50 per frame)
- light direction and quality (a cut that flips the key direction reads as a new location)
- wardrobe, hair, props (the boring one that everything else depends on)
- atmosphere density (fog that thickens between cuts looks like weather drift)
- lens character: grain, halation, bloom must be constant, or the shots feel assembled

**Practical shortcut:** measure three frames, compare p50/p95 and warmth. If warmth swings
more than ~0.15 between frames, either the grade drifts or the light source changed — say
which, and if you can't tell, put it in `## OPEN`.

---

## 5 · Audio — the invisible half of atmosphere

You almost never have the audio. So this section is `[GUESS]` unless it was actually
available, and you say so plainly at the top of it.

Still worth writing, because a human editor can read it and half of "atmosphere" is sound:

| field | allowed values |
|---|---|
| `ambience` | room tone, industrial hum, wind, traffic, rain, silence-as-a-choice |
| `spot effects` | footsteps, cloth, metal, glass, breath — name what's *in this world* |
| `dynamic range` | narrow/tight (intimate, close-mic) vs wide (large space, reverb tail) |
| `music` | absent, or: density, tempo, instrumentation family |
| `silence` | where the track drops out, and what that does |

If audio wasn't available, write two lines: the ambience this world *must* have, and the
restraint you'd apply. Mark `[GUESS]` and stop. Don't invent a soundtrack.

---

## 6 · Video-only card sections

Add to the card, after CAMERA:

```
## SHOTS
| # | in–out | size | camera | subject |

## RHYTHM
average shot length 3.1s · hard cuts · even · no holds

## CONTINUITY
grade: p50 within 0.02 across shots — [INFERRED]
light: key holds camera-left through all cut — [SEEN]

## SOUND
ambience: industrial room tone, distant traffic — [GUESS]
```

And in the invariants, add the temporal ones. A look can be broken by pacing alone:

```
6. **Every shot holds at least 2 seconds** — breaks into → cutting faster turns a
   stillness piece into a thriller
```

---

## 7 · Motion transfer, when swapping a subject

A different body moves differently, and movement is part of the look. When the cast changes:

- **gait and speed** — same distance crossed at the same speed needs a different step count
- **silhouette rhythm** — a coat or long hair swings; a fitted silhouette doesn't
- **interaction with generated field** — dust kicked up, reflections broken, shadow travelled
- **mass** — heavy things settle, light things rebound

Write these into the swap plan's hidden-stage section. Motion is hidden stage.
