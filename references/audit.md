# audit — run before emitting. Every check, every time.

A card that contradicts itself is worse than no card. Run these seven checks against your
own draft. Fix silently; never ship a known contradiction with a disclaimer.

1. **Shadow ↔ key.** Do all shadow directions point away from the stated key?
   A second shadow direction means a second light source you haven't declared.
2. **Measured ↔ described.** Does "cool and moody" survive the measured colour temperature
   ratio? Does "high key, airy" survive a measured 40th-percentile luminance of 0.18?
   If prose and numbers disagree, the prose is wrong.
3. **Palette ↔ tone.** Do the stated black point and rolloff match the measured percentile
   spread? Clipped highlights are a claim about the histogram.
4. **Speculars ↔ roughness.** Wetness can strengthen reflections; roughness controls their sharpness. Wet rough
   concrete can show both a diffuse base and broad specular reflections. Check the actual
   highlight shapes instead of treating these material properties as mutually exclusive.
5. **Geometry ↔ camera.** Does the stated distance and height actually produce the observed
   occlusion and convergence? A compressed background needs distance.
6. **Invariants ↔ card.** Is each invariant genuinely supported by `[SEEN]` or `[INFERRED]`
   evidence? An invariant resting on a `[GUESS]` is not an invariant — demote it.
7. **Cast ↔ hidden stage.** Have you found all four: shadow, reflection, silhouette edge,
   occupancy? If a cast member stands in front of a wet floor and there's no reflection
   listed, you missed one.

## Then the two honesty checks

- **Fidelity.** Would you defend each layer score to a colourist? Camera at 0.8 off a
  240p screenshot is a lie.
- **Reachability.** Every `[GUESS]` that would change the render is promoted into `## OPEN`,
  where the human can see the risk instead of inheriting it.
