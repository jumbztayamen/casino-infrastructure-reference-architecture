.PHONY: setup lint test validate docs serve

VENV := .venv
PY := $(VENV)/Scripts/python.exe
PIP := $(VENV)/Scripts/pip.exe

setup:
	python -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -e tools[dev]

lint:
	$(PY) -m ruff tools
	$(PY) -m mypy tools

test:
	$(PY) -m pytest tools/tests -q

validate:
	$(PY) -m opsarch validate --policies-dir policies

docs:
	$(PY) -m pip install mkdocs mkdocs-material pymdown-extensions
	$(PY) -m mkdocs build

serve:
	$(PY) -m mkdocs serve
