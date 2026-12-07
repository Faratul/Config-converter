OUT ?= out.json

.PHONY: install test run

install:
	pip install -r requirements.txt

test:
	python -m pytest

run:
	python src/cli.py --output $(OUT)
