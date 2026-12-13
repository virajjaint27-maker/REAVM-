#!/usr/bin/env python3
"""REAVM linter: a spec language with a grammar deserves a validator.

Validates each document type by the rules that actually apply to it:

  card      look-card.md      all claims tagged, >=3 invariants with failure clauses,
                              <=60 body lines, <=12 assets, transfers on every asset,
                              required sections, banned vocabulary
  swap      swap-plan.md      locked/replace/hidden-stage structure, all four hidden-stage
                              items present, from_card resolved
  delta     delta-card.md     base card resolved, continuity checks present
  merge     mode: hybrid      parents declared, merge block present, conflicts surfaced
  other                       skipped, not failed

Usage:
    python3 lint_card.py card.md
    python3 lint_card.py examples/*.md

Exit codes: 0 = clean (or nothing to check), 1 = errors, 2 = bad input.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CARD_REQUIRED_FM = ("reavm", "id", "source", "fidelity", "mode")
CARD_SECTIONS = ("MEASURED", "LIGHT", "INVARIANTS", "ABSENCE")
TAG = re.compile(r"\[(SEEN|INFERRED|GUESS)\]")

BANNED = [
    r"\bcinematic\b", r"\bfilmic\b", r"\bmoody\b", r"\bdramatic\b", r"\bepic\b",
    r"\bstunning\b", r"\baesthetic\b", r"\bmasterpiece\b", r"\b8k\b",
    r"\bhyperrealistic\b", r"\boctane\b", r"\bunreal engine\b", r"\bartstation\b",
    r"\btrending on\b", r"\bbest quality\b", r"\bhighly detailed\b",
    r"\bportra\b", r"\bcinestill\b", r"\bkodak\b", r"\bfujifilm\b",
    r"\barri\b", r"\balexa\b", r"\bcooke\b", r"\bzeiss\b", r"\bsigma art\b",
]
BANNED_RE = [(p, re.compile(p, re.I)) for p in BANNED]
LENS_RE = re.compile(r"\b\d{2,3}\s?mm\s?(f/|f\b)", re.I)

PLACEHOLDER = re.compile(r"<\s*[a-z][^>]*>|\bYYYY-MM-DD\b|\bTODO\b|\bTBD\b")
EXEMPT_PREFIX = ("#", ">", "|", "---", "```", "*fidelity", "diff:", "merge:")
MAX_BODY_LINES = 60


def split_front_matter(text: str) -> tuple[dict, list[str]]:
    match = re.match(r"\A---[ \t]*\r?\n(.*?)^---[ \t]*\r?$", text, re.M | re.S)
    if not match:
        return {}, text.splitlines()
    parts = ("", match.group(1), text[match.end():])
    fm = {}
    for line in parts[1].splitlines():
        if ":" in line and not line.strip().startswith("#"):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, parts[2].splitlines()


def kind_of(fm: dict) -> str:
    if not fm:
        return "other"
    if "reavm_swap" in fm:
        return "swap"
    if "reavm_delta" in fm:
        return "delta"
    if fm.get("mode", "").strip() == "hybrid":
        return "merge"
    if "reavm" in fm:
        return "card"
    return "other"


def sections(text: str) -> set[str]:
    return {m.group(1).strip() for m in re.finditer(r"^#{2,3}\s+(.+?)\s*$", text, re.M)}


def section_map(body: list[str]) -> dict[int, str]:
    current, out = "", {}
    for i, line in enumerate(body):
        m = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if m:
            current = m.group(1).strip()
        out[i] = current
    return out


# ---------------------------------------------------------------- per-kind checks


def check_card(text: str, fm: dict, body: list[str]) -> list[str]:
    errors: list[str] = []
    for key in CARD_REQUIRED_FM:
        if key not in fm:
            errors.append(f"frontmatter: missing `{key}`")
    fid = fm.get("fidelity", "")
    if "<" in fid:
        errors.append("frontmatter: fidelity is still a placeholder")
    if re.search(r"overall:\s*0\.0\b", fid):
        errors.append("frontmatter: fidelity.overall is 0.0 — score it, don't stub it")
    scores = re.findall(r"(\w+):\s*([^,}\s]+)", fid)
    if not scores:
        errors.append("frontmatter: fidelity must contain numeric layer scores")
    for key, value in scores:
        try:
            score = float(value)
        except ValueError:
            score = float("nan")
        if not 0.0 <= score <= 1.0:
            errors.append(f"frontmatter: fidelity.{key} is not a number in 0–1")
    if fm.get("mode") not in ("single", "transfer", "hybrid", "series"):
        errors.append("frontmatter: invalid mode")

    content = [ln for ln in body if ln.strip()]
    if len(content) > MAX_BODY_LINES:
        errors.append(f"length: {len(content)} non-blank body lines, cap is {MAX_BODY_LINES} — cut, don't add")

    present = sections(text)
    for sec in CARD_SECTIONS:
        if not any(sec.lower() in p.lower() for p in present):
            errors.append(f"sections: missing `## {sec}`")

    # every claim carries evidence, except tool output and synthesis blocks
    smap, untagged = section_map(body), 0
    for i, line in enumerate(body):
        s = line.strip()
        if not s or s.startswith(EXEMPT_PREFIX):
            continue
        sec = smap.get(i, "").upper()
        if sec.startswith(("MEASURED", "INVARIANTS", "OPEN")):
            continue
        if not TAG.search(s):
            untagged += 1
            if untagged <= 4:
                errors.append(f"tag: no [SEEN|INFERRED|GUESS] -> {s[:70]}")
    if untagged > 4:
        errors.append(f"tag: {untagged} untagged claim lines total")

    inv = re.search(r"^##\s+INVARIANTS\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if inv:
        items = re.findall(r"^\s*\d+\.\s+.+$", inv.group(1), re.M)
        if not 3 <= len(items) <= 5:
            errors.append(f"invariants: {len(items)} found, need 3–5")
        for it in items:
            if "[GUESS]" in it:
                errors.append("invariants: a [GUESS] cannot be an invariant")
            if not re.search(r"breaks into\s*(?:→|->)", it, re.I):
                errors.append(f"invariants: no 'breaks into ->' half -> {it.strip()[:60]}")
                break
    else:
        errors.append("invariants: block not found")

    assets = re.search(r"^##\s+ASSETS\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if not assets:
        errors.append("assets: missing `## ASSETS` block")
    if assets:
        rows = [ln for ln in assets.group(1).splitlines() if ln.strip().startswith("-")]
        if not rows:
            errors.append("assets: empty — or you forgot them")
        for row in rows:
            if "transfers:" not in row:
                errors.append(f"assets: no `transfers:` -> {row.strip()[:60]}")
                break
        if len(rows) > 12:
            errors.append(f"assets: {len(rows)} items, cap is 12 — select, don't enumerate")

    prose = "\n".join(body)
    for pattern, rx in BANNED_RE:
        m = rx.search(prose)
        if m:
            errors.append(f"banned: '{m.group(0)}' -> {pattern}")
    m = LENS_RE.search(text)
    if m:
        errors.append(f"banned: focal length '{m.group(0)}' — use perspective: wide/normal/compressed")

    for line in body:
        if PLACEHOLDER.search(line) and not line.strip().startswith("#"):
            errors.append(f"placeholder: {line.strip()[:70]}")
            break
    if "[GUESS]" in text and not any("open" in p.lower() for p in present):
        errors.append("honesty: card contains [GUESS] but has no `## OPEN` block")
    return errors


def check_swap(text: str, fm: dict) -> list[str]:
    errors: list[str] = []
    if "from_card" not in fm:
        errors.append("frontmatter: missing `from_card` — a swap plan must name its card")
    present = {p.lower() for p in sections(text)}
    for need in ("locked", "replace", "hidden stage", "watch out"):
        if not any(need in p for p in present):
            errors.append(f"sections: missing a `{need}` section")
    low = text.lower()
    for item in ("shadow", "reflection", "silhouette", "occupancy"):
        if item not in low:
            errors.append(f"hidden stage: `{item}` not re-derived — all four, every time")
    return errors


def check_delta(text: str, fm: dict) -> list[str]:
    errors: list[str] = []
    if "base_card" not in fm:
        errors.append("frontmatter: missing `base_card`")
    low = text.lower()
    if "invariant" not in low:
        errors.append("delta: no statement of which invariants must survive the sequence")
    if "p50" not in low and "continuity" not in low:
        errors.append("delta: no continuity check on grade or light")
    return errors


def check_merge(text: str, fm: dict) -> list[str]:
    errors: list[str] = []
    parents = fm.get("parents", "")
    if not parents or parents in ("[]", ""):
        errors.append("frontmatter: a merged card must declare `parents`")
    if "merge:" not in text:
        errors.append("merge: no merge block — every slot must declare a source parent")
    if "conflict" not in text.lower():
        errors.append("merge: no conflicts block — a merge that hides its conflicts is a lie")
    if not re.search(r"\bPICK\b|\bBLEND\b|\bUNION\b", text):
        errors.append("merge: no slot modes (PICK / BLEND / UNION / CONFLICT)")
    return errors


CHECKERS = {"card": check_card, "swap": check_swap, "delta": check_delta, "merge": check_merge}


def lint(path: Path) -> tuple[str, list[str]]:
    text = path.read_text(encoding="utf-8")
    fm, body = split_front_matter(text)
    kind = kind_of(fm)
    if kind == "other":
        return kind, []
    if kind in ("card", "merge"):
        errors = CHECKERS[kind](text, fm, body) if kind == "card" else CHECKERS[kind](text, fm)
    else:
        errors = CHECKERS[kind](text, fm)
    # Unfinished documents of every recognized type must fail closed.
    for key, value in fm.items():
        if not value or PLACEHOLDER.search(value) or value in ('""', "''", "null", "~"):
            errors.append(f"frontmatter: unresolved `{key}`")
    if any(PLACEHOLDER.search(line) for line in body):
        errors.append("placeholder: unresolved body content")
    return kind, errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate REAVM documents.")
    ap.add_argument("paths", nargs="+", type=Path)
    args = ap.parse_args()
    failed = 0
    for path in args.paths:
        if not path.exists():
            print(f"  ! cannot read {path}", file=sys.stderr)
            return 2
        try:
            kind, errors = lint(path)
        except (OSError, UnicodeError) as exc:
            print(f"  ! cannot read {path}: {exc}", file=sys.stderr)
            return 2
        if kind == "other":
            print(f"\n  SKIP  {path}  (not a REAVM document)")
        elif errors:
            failed += 1
            print(f"\n  FAIL  {path}  [{kind}] — {len(errors)} issue{'s' if len(errors) != 1 else ''}")
            for e in errors:
                print(f"    - {e}")
        else:
            print(f"\n  PASS  {path}  [{kind}]")
    print()
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
