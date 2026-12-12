# merge — combining look cards

Never "combine the best of both". That sentence has no procedure, so it produces mush.
Three named operations instead. Pick one before touching any file.

## The three operations

**`TRANSFER`** — take a look from A and put it on new content.
Stage moves (light, tone, colour, camera, atmosphere). Cast is replaced wholesale.
Output: a look card + staging brief for the new subject. *This is the common case.*

**`HYBRID`** — one frame, several parents. Each slot declares a **source parent**.
Blending is opt-in, never default. Output: a card + merge manifest.

**`SERIES`** — a style bible for N shots: one anchor card plus delta cards.
Output: one full card + `diff` cards that only list what changed.

## Slot modes (HYBRID only)

Every slot gets exactly one mode:

| mode | meaning | typical slots |
|---|---|---|
| `PICK` | winner-take-all, one parent | light direction, camera height, focal feel, time of day |
| `BLEND` | interpolate, with a ratio | palette, grain, contrast, Saturation |
| `UNION` | additive | assets, atmosphere — **flag occlusion risk** |
| `CONFLICT` | do not resolve — surface it to the human | physically incompatible anything |

`CONFLICT` is a real outcome, not a failure. Two references that argue are information:
A wants dusty air, B wants clean air. Silently averaging them gives you fog.
Say "kept A's dust; B's air is incompatible" and move on.

## The merge manifest

Always emit this above the merged card. Provenance is the product:

```
merge: A + B → C            mode: HYBRID
light.key        PICK    A   (low sun through the opening, camera-left)
light.ratio      PICK    A   1:6
tone.*           PICK    A   crushed blacks, soft shoulder
colour.palette   BLEND   60/40 A/B
camera.focal     PICK    B   compressed, subject isolated against far wall
assets           UNION   A+5 (2 from B)   occlusion risk: floor debris
atmosphere       PICK    A   dust in beam
conflicts        1  A dusty air vs B clean air → kept A, B's haze dropped
```

## Rules that prevent garbage

1. **Two parents must not both own the light.** One key source per frame. If both
   parents have strong directional light, it's a PICK, and you say which one lost.
2. **Never UNION two atmosphere systems** that fill the same volume.
3. **Cast from A into the stage of B** requires re-deriving all four hidden-stage items
   (shadow, reflection, silhouette edge, occupancy) against B's light. Non-optional.
4. **Transfers:no fields never cross parents.** A face, a logo, a specific building stays home.
5. **The output is a card, not a prompt.** Merge produces a spec, with fidelity scores.
6. **When parents disagree by more than one stop of exposure or a full hue family,**
   that's two looks, not one. Say so and offer to split rather than blend.

## Delta cards (SERIES)

```
diff: shot_05 ← shot_01
camera.height    eye → low
light.ratio      1:6 → 1:3   (bounce off the wet floor)
colour.palette   +12% cool in shadows
invariants held  hard shadow edge, no fill on north wall
```
Everything unlisted is inherited. This keeps an 8-shot sequence to one page plus eight stubs.
