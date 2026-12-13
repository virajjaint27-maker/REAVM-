#!/usr/bin/env bash
# REAVM self-check. Runs the whole suite: instrument, linter, verify loop, refusal paths.
# Usage: bash scripts/selfcheck.sh
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
fail=0

echo "== 1. instrument: measure the fixtures =="
python3 scripts/measure.py test/*.jpg test/*.png test/*.webp >/dev/null || fail=1
python3 scripts/measure.py test/cinematic-film-still-low-sun-dusty-garag-1.jpg | sed 's/^/    /' || fail=1

echo
echo "== 2. linter: worked examples must pass =="
python3 scripts/lint_card.py examples/*.md || fail=1

echo "== 3. linter: blank templates must fail (that's the point) =="
for template in templates/*.md; do
  if python3 scripts/lint_card.py "$template" >/dev/null 2>&1; then
    echo "    FAIL — $template passed unfinished"; fail=1
  else
    echo "    ok — $template correctly rejected"
  fi
done

echo
echo "== 4. verify loop: identity must be all PASS =="
identity="$(python3 scripts/compare.py test/cinematic-film-still-low-sun-dusty-garag-1.jpg \
  --source test/cinematic-film-still-low-sun-dusty-garag-1.jpg --json)"
status=$?
if [ "$status" -eq 0 ] && printf '%s' "$identity" | python3 -c '
import json, sys
assert all(c["state"] == "PASS" for c in json.load(sys.stdin)["checks"].values())
'; then
  echo "    ok — identical frames compare all PASS"
else
  echo "    FAIL — identity did not compare cleanly"; fail=1
fi

echo "== 5. verify loop: injected drift must be caught =="
drift="$(python3 scripts/compare.py test/render_drifted.png \
  --source test/cinematic-film-still-low-sun-dusty-garag-1.jpg --json)"
status=$?
if [ "$status" -eq 1 ] && printf '%s' "$drift" | python3 -c '
import json, sys
assert json.load(sys.stdin)["drift"]
'; then
  echo "    ok — valid drift report, exits 1"
else
  echo "    FAIL — no valid drift report"; fail=1
fi

echo
echo "== 6. refusal path: no frames, no analysis =="
out="$(python3 scripts/frames.py nope.mp4 --out test/_tmp 2>&1)"
status=$?
if [ "$status" -eq 0 ]; then echo "    FAIL — missing video accepted"; fail=1; fi
case "$out" in
  *Refusing*) echo "    ok — refuses loudly" ;;
  *) echo "    FAIL — missing refusal message"; fail=1 ;;
esac


echo "== 7. deterministic regression suite =="
python3 -m unittest discover -s tests -v || fail=1

echo
[ $fail -eq 0 ] && echo "SELF-CHECK PASS" || echo "SELF-CHECK FAIL"
exit $fail
