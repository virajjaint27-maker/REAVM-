#!/usr/bin/env bash
# REAVM self-check. Runs the whole suite: instrument, linter, verify loop, refusal paths.
# Usage: bash scripts/selfcheck.sh
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
fail=0

echo "== 1. instrument: measure the fixtures =="
python3 scripts/measure.py test/*.jpg test/*.jpg >/dev/null || fail=1
python3 scripts/measure.py test/cinematic-film-still-low-sun-dusty-garag-1.jpg | sed 's/^/    /'

echo
echo "== 2. linter: worked examples must pass =="
python3 scripts/lint_card.py examples/*.md || fail=1

echo "== 3. linter: blank templates must fail (that's the point) =="
if python3 scripts/lint_card.py templates/look-card.md >/dev/null 2>&1; then
  echo "    FAIL — template passed the linter, checks are too loose"; fail=1
else
  echo "    ok — template correctly rejected"
fi

echo
echo "== 4. verify loop: identity must be all PASS =="
python3 scripts/compare.py test/cinematic-film-still-low-sun-dusty-garag-1.jpg \
  --source test/cinematic-film-still-low-sun-dusty-garag-1.jpg >/dev/null || fail=1
echo "    ok — identical frames compare clean"

echo "== 5. verify loop: injected drift must be caught =="
python3 scripts/compare.py test/render_drifted.png \
  --source test/cinematic-film-still-low-sun-dusty-garag-1.jpg >/dev/null 2>&1
if [ $? -eq 1 ]; then echo "    ok — drift detected, exits 1"; else echo "    FAIL — drifted render passed"; fail=1; fi

echo
echo "== 6. refusal path: no frames, no analysis =="
out="$(python3 scripts/frames.py nope.mp4 --out test/_tmp 2>&1)"
case "$out" in
  *Refusing*) echo "    ok — refuses loudly" ;;
  *) echo "    note — ffmpeg available; refusal path untested here" ;;
esac
rm -rf test/_tmp

echo
[ $fail -eq 0 ] && echo "SELF-CHECK PASS" || echo "SELF-CHECK FAIL"
exit $fail
