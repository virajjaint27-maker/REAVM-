---
reavm: 1.0
id: 2026-12-12_hangar-coldfield_01
source: { kind: merged, ref: "A: hangar-beams_01 + B: cold-field-daylight_02", frames_analysed: 2 }
fidelity: { overall: 0.62, light: 0.7, tone: 0.6, colour: 0.65, camera: 0.55, atmosphere: 0.6 }
mode: hybrid
parents: [2026-12-12_hangar-beams_01, 2026-12-12_cold-field-daylight_02]
---

# MERGE MANIFEST — hangar cold field

Operation: `HYBRID`. Every slot declares a source parent. Blending is opt-in.

```
merge: A(hangar-beams) + B(cold-field-daylight) -> C
light.key          PICK    A    low sun through the window wall, camera-left, hard
light.ratio        PICK    A    no fill, ~1:12
light.quality      BLEND   70/30 A/B    keep A's hard edge, soften 30% toward B's diffuse sky
tone.*             PICK    A    crushed blacks p1 0.010, soft shoulder, warm highs
colour.palette     BLEND   60/40 A/B    A's green-black shadows survive, B's cool grey mids arrive
colour.accent.gold PICK    A
camera.height      PICK    A    low, at vehicle roof height
camera.distance    PICK    B    further back — B's empty-space scale
camera.angle       PICK    A    level
geometry           UNION   A    14 assets from A, minus the vehicles (see conflicts)
atmosphere         PICK    A    dust in beams. B's open air dropped.
```

## Conflicts — surfaced, not resolved silently

1. **A is an interior, B is an exterior.** A's darkness is enclosure; B's brightness is open
   sky. Blending the two produces a grey nowhere-place. Resolved by keeping A's interior and
   importing only B's *distance and cool mid-tones*. If you want the openness, that's a
   different operation, not a blend.
2. **B's diffuse sky contradicts A's hard-edged shadow.** Hard shadows require a small source.
   Blending quality at 70/30 keeps the edge but visibly softens it — expect to lose half of
   invariant #1 at this ratio.
3. **No sky in frame.** A window wall can't show open sky without changing the time of day.
   B's scale came from emptiness, so it was imported as distance, not as visible sky.

## Invariants that survived

1. **Light arrives as discrete beams, not as a wash** — held, but weakened by the 70/30 blend
2. **Zero fill on the shadow side** — held
3. **Green-black shadows, not neutral** — held
4. **Subject under 10% of frame** — strengthened by B's distance

## Invariants that did not survive — say this out loud

- A's **"world dwarfs the person"** depends on enclosure. With B's distance the person gets
  smaller but the room stops pressing in. This is now a different feeling, and it should be
  named: *smallness in a large space* rather than *smallness in a close dark room*.

## Honest note

This is two looks arguing. The card is coherent because every conflict was resolved
explicitly and the losses are listed. If a creator wants both the enclosure *and* the open
air, they don't need a merge — they need two shots.
