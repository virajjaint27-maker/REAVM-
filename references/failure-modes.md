# failure-modes — what generators break, by look family

Nearly every look has three things that reliably fall apart when it's rebuilt. Naming them
before the human renders is worth more than another paragraph of description. Put two or
three of these, specific to the card, into the swap plan's **WATCH OUT** section.

Use this file as a lookup, not as a checklist to dump wholesale.

---

## Hard directional light, no fill

- Shadows go **soft and grey** — generators default to soft light; the hard edge is the first thing lost
- Shadow **direction flips** between generations or between frames
- Fill creeps in — the shadow side gets detail it should not have, and the drama dies

**Watch out for:** say "single hard source, no fill" *and* "shadow side holds no detail" — twice,
in different words, because one statement of an absence is routinely ignored.

## Backlit with visible beams / haze

- Beams become **flat white wedges**, not volumetric light with falloff
- Haze fills the whole frame instead of layering, killing depth
- Subject edge blows out into a halo that eats the silhouette

**Watch out for:** specify beam *count* and *direction*, and that the beams are visible only
where they cross haze. Ungrounded "god rays" is the single most overused token in generation.

## Wet floor / reflections

- Reflections appear where geometry can't reflect, or reflect nothing
- Two subjects produce one reflection
- Reflection is too sharp for the surface's roughness

**Watch out for:** state what the surface reflects *and* its roughness in one line. Roughness
is what determines reflection sharpness — this is measurably wrong in most outputs.

## Golden hour / low sun

- The sun is placed **behind camera** instead of raking across
- Colour goes orange-and-not-much-else; the cool shadow family vanishes
- Long shadows are shortened to plausible-but-wrong lengths

**Watch out for:** give the sun an elevation and a camera-relative side, and name the shadow
colour explicitly. Sunsets default to warm shadows — if the source has cool shadows, say it twice.

## Night / practical-only lighting

- Generators add a moon, a streetlamp, or a fill that doesn't exist in the scene
- Neon goes to full saturation instead of the source's measured value
- Blacks lift to grey, losing the crush

**Watch out for:** list every light source in frame and add "no other sources." Night scenes
are where invented light is most common and most fatal.

## High-key / soft daylight interior

- Contrast drifts up — generators love drama and will add it
- Window light blows to pure white instead of holding a gradation
- Colour goes slightly cool and clinical

**Watch out for:** state the contrast spread number, and that highlights hold detail.

## Fire, smoke, dust volumes

- Smoke reads as a flat grey shape with a hard boundary
- Fire lights nothing around it (no bounce on the floor or faces)
- Density is uniform where the source has gradient

**Watch out for:** name what the volume *illuminates*, not just that it exists.

```
## Any scene with a face in it
- Skin goes plastic and evenly lit regardless of the key direction
- Eyes catch light from the wrong side
- Age, texture and pore detail get smoothed away

**Watch out for:** say "skin keeps the same key direction and shadow ratio as everything else."
```

## Text, signage, logos

- Letterforms melt; the more legible you ask for, the worse it gets
- Signage becomes the brightest object in frame
- A brand mark appears unbidden

**Watch out for:** if legible text matters, plan to composite it. Say so instead of pretending.

## Hands, crowds, animals, water

- Hands gain or lose digits; crowds resolve into one repeated body
- Water reads as plastic, foam as cotton
- Animals get anatomically plausible but wrong joints

**Watch out for:** keep these out of hero position in the composition, or budget retries.

## Any look specified with a high-contrast grade

- The grade compresses: crushed blacks become merely dark, clipped highs become merely bright
- Mid-tone contrast is lost first, which is where "punch" lives

**Watch out for:** ask for **crushed blacks AND clean mid-tone separation** explicitly.
Contrast is not one dial and most tools treat it as one.

---

## The meta-rule

Every failure above is the same underlying behaviour: **generators regress toward a safe,
soft, evenly-lit average.** The spec's job is to make the average unhelpful — by naming the
absences twice, giving numbers where a mood was asked for, and stating the physical
consequence of getting it wrong.

That's why `## ABSENCE` and `## INVARIANTS` carry more weight than any adjective in the card.
