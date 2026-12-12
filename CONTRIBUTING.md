# Contributing to REAVM

Thanks for being here. This project has one rule above all others:

> **Measure, don't admire.**

If a contribution makes the output prettier but less true, it gets declined, kindly.

---

## The bar

Before you open a pull request:

```bash
make check
```

That runs `scripts/selfcheck.sh` — the instrument, the linter, the verify loop, the refusal
paths. **It must pass.** A PR that breaks the suite will not be reviewed until it's green.

## What's most useful

| contribution | how |
|---|---|
| **A new look card** | add it to `examples/`, make it pass `scripts/lint_card.py`, and say in the PR what the invariants taught you |
| **A failure mode** | you found a look family that generators wreck in a specific way — add it to `references/failure-modes.md` with the mitigation |
| **A vocabulary gap** | a real visual property with no honest word for it — propose the term and its allowed values |
| **A measurement** | a number we should be extracting and aren't, with the maths and a fixture image |
| **A bug** | anything where the skill claimed more than it could see |

## What we're not looking for

- Compiled prompt strings for specific generators. That's the thing this project exists to
  replace — the whole point is that the card outlives the model.
- Adjectives. If a word can't be anchored to a measurement or a physical cause, it doesn't
  go in the vocabulary.
- Features that make the card longer. There's a 60-line cap and it's a feature, not a limit.
- Anything that requires a network call at analysis time.

## Style

- **Python:** standard library plus `Pillow` and `numpy`, nothing else. Type hints on public
  functions. No dependencies that need compilation.
- **Prose in `references/`:** short sentences, second person, no hedging. Every rule earns
  its place or gets cut.
- **Cards:** `[SEEN]` / `[INFERRED]` / `[GUESS]` on every claim. Invariants in the
  `— breaks into →` format. If `[GUESS]`, the card needs an `## OPEN` block.

## Adding an example card

1. Copy `templates/look-card.md`.
2. Build it from a frame you actually looked at. Put the source in `test/` if it's yours to share.
3. Run `python3 scripts/lint_card.py examples/your-card.md` until it passes.
4. In the PR, tell us **one thing the card told you that you couldn't see by eye.** That's the
   review question.

## Commits

Conventional-ish, plain English: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`.
One idea per commit.

## Review

Every PR gets a reply, usually within a few days. Small PRs get merged fast. Large ones get a
conversation first — open an issue before writing anything substantial.

## Credit

Contributors are listed in the release notes. If you'd like your work credited differently,
say so in the PR.

---

By contributing you agree your work is licensed under the [MIT licence](LICENSE).
