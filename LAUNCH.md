# Launch kit

Everything needed to publish REAVM properly. Copy-paste ready. No engagement farming, no bots,
no fake stars — the tool either saves people time or it doesn't.

---

## 1. Publish (5 commands)

Replace `virajjaint` if your GitHub username differs.

```bash
cd reavm
git init -b main
git add -A
git commit -m "feat: REAVM 1.0.0 — reverse-engineer any look into a buildable recipe"
git remote add origin https://github.com/virajjaint/reavm.git
git push -u origin main
```

Create the repo first at <https://github.com/new> — name `reavm`, public, **no** README/gitignore
(the repo already has them).

## 2. Repo settings that matter

| setting | value | why |
|---|---|---|
| Description | `Reverse-engineer any video, photo, or link into a buildable look recipe. Measures before it describes. The same look, your characters.` | this is what shows in search |
| Website | your launch post or landing page | |
| Topics | see below | the single highest-leverage discovery lever on GitHub |
| Social preview | upload `assets/social-preview.png` | stops the repo looking like a script dump |
| Discussions | on | look-card library lives there |
| Issues | on, with templates | already included |
| Releases | tag `v1.0.0` with the CHANGELOG section as notes | |

### Topics (paste into repo settings)

```
cinematography  look-dev  prompt-engineering  ai-film  video-generation  image-analysis
reverse-engineering  claude-skill  claude  ai-agents  sora  veo  kling  midjourney  flux
stable-diffusion  creative-tools  visual-language  spec-language  filmmaking
```

Twenty is the cap; those twenty are chosen because each is a search someone actually types.

### About section

```
Reverse-engineer any video, photo, or link into a buildable look recipe.
Measures before it describes. Built by a 15-year-old who was tired of 100-hour guesses.
```

## 3. Release notes — v1.0.0

> **REAVM 1.0.0 — the recipe, not the prompt**
>
> You see a shot. You can't say why your version of it looks wrong. That gap is the whole
> project.
>
> REAVM reverse-engineers a reference into a one-page **look card**: measured palette, luminance
> percentiles, warmth ratio, saturation by band, grain, plus 3–5 **invariants** — the things
> that, if broken, mean it's no longer that image — and a **swap plan** for putting your own
> character into a proven look.
>
> Then it checks your render against the original and tells you what drifted, in numbers.
>
> - `measure.py` — the instrument
> - `compare.py` — the verify loop (7 axes, exits 1 on drift so CI can gate on it)
> - `lint_card.py` — a type-aware validator for a spec language
> - video layer set, merge algebra, failure library, opening protocol
> - 2 worked look cards, a swap plan, a merge manifest, a full session transcript
>
> **The promise:** the same look, your characters. 95% of the frame, 100% yours. Not exact —
> never exact.
>
> MIT. No API keys. Nothing leaves your machine.

## 4. X / Twitter thread

**1/**
I spent 100 hours reverse-engineering one shot and still got it wrong.

So I built a tool that measures the frame before it describes it.

It's called REAVM. Free, MIT, and it's the thing I wish existed at 14.

**2/**
The problem isn't prompts. It's that you can *see* the look and can't *say* it.

Prompt tools answer that with more adjectives.

REAVM answers with numbers: palette coverage, luminance percentiles, warmth ratio, saturation
by band, grain sigma. Then the description has to agree with them.

**3/**
Here's what that catches. On a reference I tested:

`saturation: shadows 0.61 / highlights 0.21`

The colour lives in the dark and dies in the bright. Inverted from almost every night shot.

That's the whole signature, and no prompt would ever have told you.

**4/**
Then it names the invariants — 3 to 5 things that, if broken, mean it's not that image anymore.
Each with a "breaks into →" so you know what failure looks like before you burn a render.

**5/**
And it separates CAST from STAGE.

Stage: light, tone, colour, camera. Must stay.
Cast: your character. Swapped.

Plus the hidden stage nobody re-derives — their shadow, reflection, silhouette edge, occupancy.
Swap the person and all four break. That's why "same look different character" looks pasted-on.

**6/**
The part I'm proudest of: it checks your render.

Cool whites came back warm peach? dE 27.3.
Warmth 0.662 → 1.077. Drift.
Framing 1.7° off? Don't touch it.

That's a diagnosis, not an opinion.

**7/**
Built by me. I'm 15.

MIT, no API keys, nothing leaves your machine.

If it saves you a hundred hours, post the look card.

github.com/virajjaint/reavm

### Thumbnails, per platform

| where | file |
|---|---|
| repo hero / X header | `assets/thumbnails/01-reavm.jpg` |
| YouTube thumbnail | `assets/thumbnails/02-one-hour.jpg` |
| Reddit / blog header | `assets/thumbnails/03-measure.jpg` |
| GitHub social preview | `assets/social-preview.png` |

All three are 1280×720, and all three are rebuilt from source by
`python3 assets/build_thumbnails.py`.

## 5. Show HN

**Title:** Show HN: REAVM – reverse-engineer a film look into a measurable spec

> I kept seeing shots I loved and failing to rebuild them. Every tool I tried described the
> image in adjectives, which is exactly the part I already understood.
>
> REAVM separates measurement from description. A script extracts palette coverage, luminance
> percentiles, warmth ratio, saturation by band, grain and composition weight. Then the model
> has to write a one-page card that *agrees* with those numbers, tag every claim as
> seen/inferred/guessed, and name 3–5 invariants that can be falsified.
>
> There's a linter for the card format, and a compare tool that diffs your render against the
> source on seven axes and prints the patch to apply.
>
> Deliberately model-agnostic — no prompt strings. That costs automatic verification; the
> compare step is manual instead. Tradeoff explained in docs/architecture.md.
>
> Python + Pillow + numpy. No network calls. MIT.

## 6. Reddit — r/aivideo, r/StableDiffusion, r/Filmmakers, r/promptengineering

Use **one** subreddit per week, and tailor the title. Lead with the demo, not the repo:

> **Title:** I built a tool that measures a reference frame before it describes it — here's what
> it caught that I'd missed for months
>
> Show the measure output and the one counter-intuitive number. Explain the invariant idea.
> Link the repo at the bottom, not the top. Answer every comment for the first two hours — that
> matters more than the post.

Do not cross-post the same text on the same day. It reads as spam and it is spam.

## 7. Discord / community blurb

> **REAVM — turn a reference into a recipe**
> Drop a frame, get a one-page look card: measured palette, luminance, warmth, saturation by
> band, plus the 3–5 invariants that make or break the look. Includes a swap plan for putting
> your own character in, and a compare tool that tells you what drifted when your render comes
> back wrong. MIT, no keys, runs locally. → github.com/virajjaint/reavm

## 8. First 30 days

| week | do |
|---|---|
| 1 | publish, set topics + social preview, tag v1.0.0, post the X thread |
| 2 | one Reddit post, answer everything; open 3 `good first issue` tickets |
| 3 | post a look card built from a *user's* reference — proof, not marketing |
| 4 | Show HN, then a short write-up: "what the instrument caught that I missed" |

The thing that actually spreads this is a look card someone else made. Ask for it in every
thread: *"post the card."*

## 9. Ethics, briefly

- No star-for-star, no bought stars, no alt accounts. It's detectable and it permanently caps
  a repo's credibility.
- Don't claim "exact." The 95% framing is the honest one and it's also the more convincing one.
- If someone shows you a regression, fix it in days, publicly. That's the whole growth strategy.
- Credit contributors by name in release notes.
