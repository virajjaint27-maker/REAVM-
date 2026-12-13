.PHONY: check measure lint clean help

help:
	@echo "make check    run the full suite (instrument, linter, verify loop, refusals)"
	@echo "make lint     validate worked examples (blank templates intentionally fail)"
	@echo "make measure  measure the fixture images"
	@echo "make clean    remove caches and extracted frames"

check:
	@bash scripts/selfcheck.sh

lint:
	@python3 scripts/lint_card.py examples/*.md

measure:
	@python3 scripts/measure.py test/*.jpg test/*.png test/*.webp

clean:
	@rm -rf scripts/__pycache__ frames test/_tmp .pytest_cache
	@find . -name '*.pyc' -delete
	@echo "clean"
