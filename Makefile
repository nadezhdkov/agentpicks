# Run `make install` once, then `make verify` before every commit.

PY := .venv/bin/python

.PHONY: install verify test validate

install:
	python3 -m venv .venv
	$(PY) -m pip install -q -r requirements.txt

validate:
	$(PY) scripts/validate.py

test:
	$(PY) -m unittest discover -s tests -v

verify: validate test
	@echo "verify: ok"
