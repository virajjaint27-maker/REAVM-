.PHONY: check measure lint clean help

help:
	@echo "make check    run the full suite (instrument, linter, verify loop, refusals)"
	@echo "make lint     validate every document in examples/ and templates/"
	@echo "make measure  measure the fixture images"
	@echo "make clean    remove caches and extracted frames"

check:
	@bash scripts/selfcheck.sh

lint:
	@python3 scripts/lint_card.py examples/*.md templates/*.md

measure:
	@python3 scripts/measure.py test/*.jpg test/*.jpg

clean:
	@rm -rf scripts/__pycache__ frames test/_tmp .pytest_cache
	@find . -name '*.pyc' -delete
	@echo "clean"
