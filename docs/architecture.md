# Architecture

Why the machine is shaped this way. Every decision here exists because the obvious
alternative fails in a specific, observable way.

---

## The core split: measurement and description are separate systems

Most image-to-prompt tools are one system: a vision model looks and talks. That conflates two
different things — *what is measurable* and *what must be interpreted* — and it lets an
interpretation quietly overwrite a fact.

REAVM splits them:

```
pixels ──► measure.py ──► numbers ──┐
                                    ├──► the model reasons over both ──► the card
pixels ──► the model's eyes ────────┘
```

The numbers are not a suggestion. If the prose disagrees with the measurement, **the prose is
wrong** (`SKILL.md`, hard rule 1). That single constraint kills the most common failure in this
space: a confident sentence about "warm golden light" over a frame that measures cool.

It also gives the model something to be *right* about. Interpretation is unverifiable;
`p50 0.187` is not.

---

## Why the layers are ordered

`frame → geometry → assets → light → tone → colour → camera → atmosphere → lineage → absence`

Not alphabetical, not aesthetic. It's a causal chain:

- **Light** explains **shadow**.
- **Shadow** explains **form**.
- **Form** explains what a **material** must be.
- **Material** explains the shape of a **specular**.

Read camera before light and you'll describe compression that the shadows contradict. Read
assets before geometry and you'll list objects without knowing which plane they sit on, which
makes the depth unreproducible. The order is the cheapest correctness check available, and it
costs nothing.

---

## Why invariants exist

A card without invariants is a description: 60 true statements with no ranking. A creator can't
act on 60 statements — they need to know which five, when broken, mean it's a different image.

Invariants are the compression step. They're also the only part of the card that can be
*falsified*: `compare.py` checks the measured axes against them, and a render either holds them
or doesn't.

They're written last, deliberately. An invariant can only be spotted after the frame has been
read — it's a fact about the whole, not about a field.

---

## Why `compare.py` is a separate script

The skill is deliberately model-agnostic: it emits a spec, not a prompt. That means it cannot
render, which means it cannot verify itself.

Two options were on the table:

1. Emit prompts for one generator so the skill can round-trip its own output. Fast, but welds the
   card to one dialect and makes the asset expire on the next model release.
2. Stay agnostic and close the loop with a human-in-the-middle step.

We took (2). `compare.py` compares the human's render against the source on seven axes, so
verification is *measured* even though it's *manual*. The cost is a round trip. The benefit is
that a card written today still describes a frame in three years.

---

## Why the linter is non-negotiable

A spec language with a grammar but no validator is a style guide. `lint_card.py` makes the
grammar enforceable: an untagged claim, a soft invariant, a 64th line, a stray "cinematic" —
each is a build failure rather than a review comment.

It's also the cheapest quality control possible, because it runs in milliseconds and never
depends on the model's mood. CI gates on it.

The linter is **type-aware**: a card, a swap plan, a delta card and a merge manifest obey
different rules, and a document that isn't any of them is skipped rather than failed.

---

## Why `PICK` / `BLEND` / `UNION` / `CONFLICT`

"Combine the best of both references" is not a procedure. It has no failure mode you can see,
so it fails silently — you get a wash that has neither look's character.

Giving each slot a mode forces the question *who owns this?* per field. `CONFLICT` exists
because two references that disagree are information, not an error: A wants dusty air, B wants
clean air, and averaging them produces fog. Naming the loss is the product.

---

## Fidelity scores

Self-scored, per layer, 0–1. They're a contract about what the tool knows.

The tool cannot verify its own scores, so it is instructed to be conservative and to state the
ceiling when the source limits it (a 240p screenshot cannot score 0.8 on camera). Every `[GUESS]`
that would change the render is promoted into `## OPEN`, where the human sees the risk instead
of inheriting it.

This is the least enforceable part of the system, and it's called out as such.

---

## Dependency policy

`Pillow` and `numpy`. Nothing else, ever, at analysis time.

No network calls, no API keys, no telemetry, no model hosting. A look card built from someone's
client footage must never leave their machine, and a tool that needs an account to describe an
image has no business in a studio workflow.

`ffmpeg`/`yt-dlp` are optional and only used by `frames.py`, which refuses loudly when they're
missing rather than proceeding on imagined frames.

---

## Extension points

| you want | touch |
|---|---|
| a new measurement | `scripts/measure.py`, then surface it in `templates/look-card.md`'s MEASURED block |
| a new drift axis | `TOL` dict and `detect()` in `scripts/compare.py` |
| new vocabulary | `references/vocabulary.md`, and the banned list in `scripts/lint_card.py` |
| a new document type | `kind_of()` + a checker in `scripts/lint_card.py` |
| a new look family's failures | `references/failure-modes.md` |

Everything else is prose, and prose is the cheapest thing to change.
