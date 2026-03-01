PYTHON ?= python3
SRC_DIR := src

.PHONY: install install-dev test lint typecheck

install:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements.txt

install-dev:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements-dev.txt

test:
	PYTHONPATH=$(SRC_DIR) $(PYTHON) -m unittest discover -s tests -p "test_*.py"

lint:
	$(PYTHON) -m ruff check src tests

typecheck:
	PYTHONPATH=$(SRC_DIR) $(PYTHON) -m mypy src
