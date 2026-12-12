---
reavm_swap: 1.0
from_card: 2026-12-12_hangar-beams_01
your_subject: "my character — 1.72m, long dark coat, short hair, carrying a bag"
---

# SWAP PLAN — put your character in the hangar

## LOCKED — stage, do not touch

| field | value | why it's load-bearing |
|---|---|---|
| light.key | low sun through the window wall, camera-left, ~15° above floor, hard | defines every shadow in frame; the whole card collapses without it |
| light.ratio | no fill, ~1:12 | the drama is the falloff, not the brightness |
| tone | crushed blacks p1 0.010, soft shoulder | sets the era; lifted blacks turn this into a different film |
| colour | shadows green-black `#060d0b` at 48%, warm highlights desaturated | the single most-reproducible signature in the frame |
| camera | low, far, full environment, dead level | decides that the world dwarfs the subject |

## REPLACE — cast

| field | was | becomes |
|---|---|---|
| figure | lone silhouette, dark clothing, standing centre | your character, coat, bag, walking |
| vehicles | pickup + classic sedan | optional — keep both unless you want an empty hangar |

Keep the vehicles if you can. They set the scale of the world and give the light something
to throw shadows across. An empty hangar loses a third of the light behaviour.

## HIDDEN STAGE — re-derive all four

1. **shadow** — was: long, hard, thrown right-to-left, roughly 3× body height. With yours:
   a coat widens the silhouette shadow at the hem; the bag adds a second mass that will read
   as a lump if it's carried low. Carry it high and tight to the body, or the shadow turns clumsy.
2. **reflection** — the polished floor returns a weak, blurred vertical smear under each
   vehicle. Your character needs the same smear beneath the coat hem, or they will float.
   This is the fastest way to spot a bad comp: feet with no reflection on that floor.
3. **silhouette_edge** — rim light exists on the *right* edge of the body only, because the
   sun is behind-left. Short hair takes the rim cleanly; long hair or a wide hood kills it and
   the head loses separation from the dark.
4. **occupancy** — the figure fills under 10% of frame height. This is invariant #5. If your
   character is framed any larger, the look is gone — you'll have a portrait in a dark room
   instead of a person dwarfed by a world.

## RELIGHT BRIEF — for your character

- **Key:** camera-left, low, hard. Face is in shadow — do not add fill to "see them better."
  If the face must read, turn the head, don't light it.
- **Rim:** right edge, motivated by the window wall behind-left. Thin, hard, continuous.
- **Bounce:** floor sheen gives a weak warm lift from below — under the chin, under the coat.
- **Placement:** 6–9m from the far wall, standing on the light-streak band, not beside it.
  Eyeline slightly below frame centre; the beams must pass *over* the head.
- **Grade:** your subject sits in the same crushed range — deepest values at p1, no lifted
  blacks on the coat. The coat should be nearly the same value as the background and
  separated only by that rim light.

## WATCH OUT

- **Long hard shadows expose a bad cutout instantly.** Shoot or generate the shadow, don't fake it.
- **No fill gets "helpfully" added** by most generators — the shadow side will come back with
  detail. State the absence twice: "no fill" and "no detail on the shadow side."
- **Dust in the beam is doing the atmospheric work.** Without it the beams vanish and you're
  left with a dark room and a bright window.

## VERIFY

Render it, bring the frame back, run `python3 scripts/compare.py render.png --source reference.png`.
Judge it on: p50 luminance (should be ~0.086), warmth ratio (~1.33), crushed black point
(~0.010), and shadow direction holding camera-left. Then I patch the card where it drifted.
