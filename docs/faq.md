# FAQ

### Isn't this just image-to-prompt?

No, and the difference is the point. Image-to-prompt gives you a sentence. REAVM gives you a
document with a grammar: measured numbers, per-claim evidence tags, and 3–5 falsifiable
invariants that say what happens when you get it wrong. Then it validates the document and,
when you come back with a render, diagnoses the drift numerically.

One is a caption. The other is a spec you can build against.

### Why won't it give me a prompt?

Because a prompt is a bet on one model's dialect, and that bet expires. The card is
model-agnostic: hand it to Veo, Kling, Midjourney, Flux, or a human DP. If you want something
to paste, ask for the plain-language brief — one paragraph, no dialect tokens.

The trade is real: no compiled prompt means the skill can't render, so it can't verify itself.
We close that loop manually with `compare.py` instead.

### Does it need internet or an API key?

No. `measure.py`, `compare.py` and `lint_card.py` read local files and print to stdout. Nothing
leaves your machine. Only `frames.py` touches the network, and only when you hand it a URL.

### Can it do video?

Yes — but it doesn't "watch" it. It samples ~1 frame/second up to 20 frames, picks a key frame
for the card, and adds three passes: a shot list with timecodes, cut rhythm and continuity, and
an audio layer. It will tell you how many frames it actually saw. If it couldn't extract frames,
it refuses rather than guessing from a title.

### Why is the card capped at 60 lines and 12 assets?

Because a 200-line card is a card nobody reads, and because selection is the product. Deciding
what *doesn't* go in is most of the expertise. If something can't survive the cut, it probably
wasn't load-bearing.

### Why does it refuse to name a lens or a film stock?

Because it can't know. Focal length and stock aren't recoverable from pixels — anything that
claims otherwise is confabulating, and a confident wrong number is worse than an honest
`perspective: compressed`. This is the fake-precision rule, and it's enforced by the linter.

### What's a "hidden stage"?

The part of the world that exists only because of the subject: their shadow, their reflection,
the rim light on their silhouette edge, and how much of the frame they occupy. Swap the person
and all four change. That's why "same look, different character" normally comes out looking
pasted-on — nobody re-derives them.

### Is this legal? Can I copy someone's shot?

Analysing a look is fine — style and lighting aren't protected, and you're learning a technique.
What's not fine: lifting someone's actual footage, reproducing a real person's likeness, or
passing off a copied frame as original. The tool will mark a specific face as `transfers: no`
and won't help you reproduce an identifiable person.

### Can I use the output commercially?

Yes. MIT licence, output is yours. Attribution is appreciated, not required.

### Why is the fidelity score sometimes low?

Because the tool is honest about its inputs. A 240p screenshot can't support a confident claim
about camera or material, so it caps the score and says why. A low number here is the tool
working, not failing.

### It said my frame "looks synthetic." Why?

Because the physics gave it away — reflections that don't match the geometry above them, or
figures that resolve into blobs. That's useful: a generated reference has decorative light, so
reproducing it produces a plausible frame rather than a physically consistent one. The card
will say so and you can decide.

### Does it work with a paused still from a video I liked?

That's the main use case. One screenshot is enough. Sharper is better; 1080p or above and it'll
be confident about materials and camera behaviour.

### What if I have no reference and just a vibe?

It'll ask for a frame, because there's nothing to measure and it won't invent numbers. That
refusal is deliberate — the alternative is exactly the confabulation this project exists to
replace.

### How do I contribute a look card?

Add it to `examples/`, make `python3 scripts/lint_card.py examples/your-card.md` pass, and in
the PR tell us one thing the card told you that you couldn't see by eye. See
[CONTRIBUTING.md](../CONTRIBUTING.md).

### Who built this?

[Viraj Jaint](https://github.com/virajjaint), 15. He got tired of watching creators — himself
included — spend a hundred hours guessing at a look they could already see.
