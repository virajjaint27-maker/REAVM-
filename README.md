<div align="center">

<img src="assets/thumbnails/01-reavm.jpg" alt="REAVM — reverse-engineer any look into a buildable recipe" width="100%">

# REAVM

🎬 **Reverse-engineer images and video into reusable visual recipes for AI filmmaking.**

REAVM is an open-source visual analysis and prompt-engineering toolkit. Measure a reference
image or video frame, create a look card and swap plan, and compare generated renders for
visual drift. Use the recipes with your own characters and your choice of image or video
generator; REAVM does not generate images or video itself.

[![Version](https://img.shields.io/badge/version-1.0.0-000000?style=flat-square)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MIT-000000?style=flat-square)](LICENSE)
[![Self-check](https://img.shields.io/badge/self--check-passing-2ea043?style=flat-square)](scripts/selfcheck.sh)
[![Python](https://img.shields.io/badge/python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-d97757?style=flat-square)](SKILL.md)
[![PRs](https://img.shields.io/badge/PRs-welcome-000000?style=flat-square)](CONTRIBUTING.md)
[![Stars](https://img.shields.io/github/stars/virajjaint/reavm?style=flat-square&color=000000)](https://github.com/virajjaint/reavm/stargazers)

[Visual walkthrough](#visual-walkthrough-from-reference-to-result) · [The problem](#the-100-hours) · [What it does](#what-it-does) · [60-second demo](#60-second-demo) · [Install](#install) · [How it works](#how-it-works) · [Who it's for](#who-this-is-for) · [Contributing](#contributing)

</div>

---

> ✨ **The same look, your characters. 95% of the frame, 100% yours.**
>
> Not "exact." Anyone promising you exact is selling something. Exact dies on the first
> render. 95% of a look with your own cast is a film.

---

## Visual walkthrough: from reference to result

🎥 A real example of transferring a dark-fantasy look to a new idea. The screenshots show the
journey from reference to a generated **still image**, not a finished video. The full look card
and swap plan are not visible in these screenshots.

### Step 1 — Find a look you want to carry over

🖼️ Start with a reference. Here, a knight, a looming creature, electric-blue light and fog set the
dark-fantasy direction.

<img src="assets/walkthrough/01-reference.jpg" alt="Dark-fantasy reference: a knight beneath a horned creature, blue lightning and fog" width="400">

### Step 2 — Share your references and goal

📎 Give REAVM your reference frames and explain what you're making. In this example, the creator
shared seven screenshots and asked for the same kind of visuals and environment for an AI
dark-fantasy video.

<img src="assets/walkthrough/02-share-references.jpg" alt="Conversation showing seven reference screenshots and a request for dark-fantasy visuals" width="400">

### Step 3 — Get the look card and swap plan

📋 REAVM turns the visual analysis into a **look card** (the recipe and its invariants) and a
**swap plan** (what to keep and how to introduce your own subject). The screenshot shows the
beginning of each document; it does not show the complete files.

<img src="assets/walkthrough/03-look-card-swap-plan.jpg" alt="Partial previews of the moonlit dark-fantasy swap plan and look card" width="400">

### Step 4 — Ask for a generation prompt

✍️ Attach your look card and swap plan, name your image or video tool, and describe your idea.
Ask the assistant to follow the recipe and its invariants when writing the prompt.

<img src="assets/walkthrough/04-prompt-template.jpg" alt="Example request for a generation prompt using a look card, swap plan, tool and video idea" width="550">

### Step 5 — Bring your own idea

🐉 Here the creator attached the documents and reference images, then asked for **a knight riding
a big black dragon** in the same visual world.

<img src="assets/walkthrough/05-new-idea.jpg" alt="Conversation with the idea of a knight riding a big black dragon" width="400">

### Step 6 — See the result

🌙 The generated still shows the new knight and dragon under a blue moon, above a dark forest.
Use the result as a starting point; to check for visual drift, compare a render against your
reference using the [verify loop](#the-verify-loop).

<img src="assets/walkthrough/06-final-result.jpg" alt="Generated image of a knight riding a black dragon over a moonlit forest" width="400">

---

## The 100 hours

⏳ You saw a shot. You loved it. You spent a hundred hours guessing at prompts, rewatching,
squinting at stills — and the thing you got back was *almost* right in a way you couldn't
name.

That gap has a name: **you can see it, you can't say it.**

Every prompt tool in the world answers that gap with more adjectives. REAVM answers it with
**measurement**. It reads the frame like an instrument, writes the recipe down in a language
with a grammar, tells you the five things that must not break, and then — this is the part
nobody else does — it checks your render against the original and **tells you exactly what
drifted, in numbers.**

Then it hands you a file. Yours forever. Model-agnostic. Doesn't rot when the next
generator ships.

---

## What it does

| | |
|---|---|
| 📏 **Measures before it describes** | Palette in hex with coverage %, luminance percentiles, warmth ratio, saturation *by band*, grain σ, edge density, composition weight. Prose that contradicts the numbers gets rewritten. |
| 🧅 **Reads in layers, in order** | Light explains shadow, shadow explains form, form explains material. Out of order, you confabulate. |
| 🏷️ **Tags every claim** | `[SEEN]` · `[INFERRED]` · `[GUESS]`. A guess is never dressed as a fact. |
| 🔒 **Names the invariants** | 3–5 things that, if broken, mean it's no longer this image — each with a *"breaks into →"* so you know what failure looks like before you burn a render. |
| 🎭 **Separates cast from stage** | What must stay, what you swap, and the **hidden stage**: the shadow, reflection, silhouette edge and occupancy that exist only *because of* the cast. |
| ✅ **Lints its own output** | A spec language with a grammar deserves a validator. Cards that don't pass don't ship. |
| 🔍 **Verifies** | Bring your render back. Palette distance, luminance curve, key direction, occupancy. Patches the card where it drifted. |

---

## 60-second demo

```console
$ python3 scripts/measure.py reference.png

  palette        #050b12 28% · #182332 22% · #374154 20% · #8d6f72 12% · #1a7ec1 9% · #cad1d2 9%
  luminance      p1 0.006 · p5 0.016 · p50 0.187 · p95 0.789 · p99 0.983
  warmth R:B     0.662
  saturation     shadows 0.608 · mids 0.454 · highs 0.208
  grain sigma    0.0101   edge density 0.0529
```

🔎 Two of those numbers are doing all the work:

- **`saturation: shadows 0.61 / highs 0.21`** — the colour lives in the dark and dies in the
  bright. That's inverted from almost every night shot, and it's the whole signature.
- **`p99 0.983` vs the subject's ~0.60** — the subject is *not* the brightest thing in her own
  frame. She's separated from the background by **focus, not brightness.**

Everyone who tries to clone this lights the subject brighter. It looks pasted-on forever, and
they never find out why. That's invariant #1, and it exists because the instrument measured
before the model was allowed to describe.

---

## The verify loop

🔁 The part that makes it a tool instead of a prompt pack. Your render comes back wrong:

```console
$ python3 scripts/compare.py render.png --source reference.png

  axis               delta   state
  --------------------------------
  palette          14.500     WARN
  luminance         0.067     WARN
  contrast          0.107     WARN
  warmth            0.415    DRIFT
  saturation        0.351    DRIFT
  occupancy         0.005     PASS
  key_azimuth       1.735°     PASS

  palette, worst offenders first:
    source #cad1d2 (9%) -> render #e8b79d   dE 27.3

  DRIFT — patch the card, don't rewrite it:
    - warmth: render warmed -> restate the shadow colour in ## COLOUR
    - saturation: saturation band moved: check whether shadows or highlights carry the colour
```

**Your cool whites came back warm peach.** dE 27.3 — invariant #2 broken, exactly as written.
Your framing is 1.7° off: don't touch it. That's not an opinion about your render. That's a
diagnosis.

---

## Install

```bash
git clone https://github.com/virajjaint27-maker/REAVM-.git
```

💬 Then talk to it:

> *"reverse engineer this frame"* · *"make my shot look like this clip"* ·
> *"what's the recipe for this video"* · *"same look, different character"*

🧰 **Requirements:** Python 3.9+, `Pillow`, `numpy`. Nothing else. No API keys, no network calls,
nothing to leak. `ffmpeg` and `yt-dlp` only if you want video and links.

```bash
pip install -r requirements.txt
make check          # the full suite: instrument, linter, verify loop, refusal paths
```

---

## How it works

```
        ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
 input  │  INGEST  │ → │ MEASURE  │ → │   READ   │ → │ CAST vs  │
 ─────► │ frames   │   │ the      │   │ layers,  │   │  STAGE   │
        │ or link  │   │ numbers  │   │ in order │   │ + hidden │
        └──────────┘   └──────────┘   └──────────┘   └──────────┘
                                                            │
        ┌──────────┐   ┌──────────┐   ┌──────────┐          │
 output │  VERIFY  │ ← │  LINT    │ ← │ INVARIANT│ ◄────────┘
 ◄───── │ compare  │   │ grammar  │   │  + AUDIT │
        │  + patch │   │ checks   │   │          │
        └──────────┘   └──────────┘   └──────────┘
```

🗂️ Four artifacts, three operations:

| artifact | what it is |
|---|---|
| **Look card** | the recipe — one page, ≤60 lines, every claim tagged, invariants included |
| **Swap plan** | locked / replace / hidden stage / relight brief — put *your* subject in *this* frame |
| **Delta card** | continuity for N shots: one anchor plus diffs, not eight documents |
| **Merge manifest** | multi-parent specs with every conflict surfaced, never smoothed into fog |

| operation | use |
|---|---|
| `TRANSFER` | take a look, put it on your content — the common case |
| `HYBRID` | one frame, several parents, each slot declaring its source |
| `SERIES` | one style bible, N shots |

It never does "combine the best of both." That sentence has no procedure, so it produces mush.

---

## What it refuses

🚫 A tool that serves everyone serves nobody. REAVM will not:

- **Analyse frames it didn't see.** No card from a title, caption, or thumbnail description.
- **Fake precision.** No film stocks, no lens brands, no `8k masterpiece` tokens. If the text
  isn't legible in the frame, it isn't in the card.
- **Give you a focal length.** It isn't in the pixels. `perspective: compressed` is honest;
  `85mm f/1.4` is a guess you'll trust.
- **Average two conflicting references into fog.** Conflicts get surfaced, with the loss named.
- **Praise the image.** It describes, measures, flags. Flattery means it stopped looking.
- **Promising "exact."** 95%, honestly scored per layer, with the gap written down.

---

## Who this is for

- 🎬 **AI filmmakers** who need the look across six shots without it drifting
- 🛍️ **Small brand studios** whose product looks pasted into someone else's world
- 🎨 **Creative directors** who have to explain a reference without pointing at it
- 📷 **Photography and film students** with taste and no vocabulary
- 📚 **Prompt collectors** whose library rots every model update

**Not for:** one-click filters, frame-for-frame copying, text-critical work, or anyone without
a reference. Also: it will give you a *look*, never a real person's likeness.

---

## Press kit

Everything in `assets/` is generated, not hand-placed — `assets/build_thumbnails.py` composites
the typography over the art, so the wordmark is exact and the glow is identical across the set.
Fonts aside, there are no dependencies.

| asset | use |
|---|---|
| `assets/thumbnails/01-reavm.jpg` | project hero, X/LinkedIn header, README top |
| `assets/thumbnails/02-one-hour.jpg` | YouTube thumbnail — the promise in one number |
| `assets/thumbnails/03-measure.jpg` | Reddit / blog post — the discipline |
| `assets/social-preview.png` | GitHub social preview (1280×640, upload in repo settings) |
| `assets/banner.svg` | vector wordmark, for print or anywhere raster looks soft |
| `assets/logo.svg` | repo avatar |

```bash
python3 assets/build_thumbnails.py     # rebuild the set
```

---

## Repo map

```
SKILL.md                     the protocol — what to do, in what order, what not to do
references/
  first-contact.md           the opening sixty seconds
  protocol.md                stage-by-stage method, and how to write invariants
  schema.md                  every field, allowed values, cast/stage rules
  vocabulary.md              controlled vocabulary + the banned list
  motion.md                  video: shot list, cut rhythm, continuity, audio
  merge.md                   TRANSFER / HYBRID / SERIES + slot algebra
  failure-modes.md           what generators break, by look family
  audit.md                   the contradiction checklist
templates/                   look card · swap plan · delta card
scripts/
  measure.py                 the instrument
  compare.py                 the verify loop
  lint_card.py               the spec-language linter
  frames.py                  link/file → frames, fails loudly
  selfcheck.sh               the whole suite
examples/                    two worked cards, a swap plan, a merge, a full session
docs/                        architecture + FAQ
```

---

## From the founder

> I'm **Viraj Jaint**, 15. I got tired of watching creators — me included — spend a hundred
> hours guessing at a look they could already see, and still come back with something that
> felt wrong for reasons nobody could name.
>
> REAVM is what I wanted to exist: something that measures instead of admires, tells the truth
> about what it doesn't know, and hands you an asset instead of a memory of a tutorial.
>
> If it saves you a hundred hours, the only thing I ask is that you post the look card.

— **Viraj Jaint**, founder · [@virajjaint](https://github.com/virajjaint27-maker)

---

## Contributing

🤝 Issues and PRs are welcome — `good first issue` is a real label here, and every contribution
gets a reply. Read [CONTRIBUTING.md](CONTRIBUTING.md) first; the bar is `make check` passing
and one worked example.

If you build a look card worth keeping, open a PR with it in `examples/`. The library is the
point. **Trade cards, not prompts.**

---

## Licence

[MIT](LICENSE) © Viraj Jaint

<div align="center">

<br>

⭐ **If this saves you a hundred hours, star it so the next creator finds it.**

<br>

`measure` · `commit` · `verify` · `repeat`

</div>

---

The real magic that nobody has told: the dark fantasy Scale is here in free!

[https://github.com/virajjaint27-maker/dark-fantasy-skill](https://github.com/virajjaint27-maker/dark-fantasy-skill)

🧙🏻🔮🌌
