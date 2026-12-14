PYTHON = python3
NAME = a_maze_ing.py
CONFIG = config.txt
VENV = .venv/bin/
PACKAGE = mazegen-1.0.0-py3-none-any.whl
REMOVE = __pycache__ mazegen/__pycache__ .mypy_cache
BUILD_DIRS = build dist mazegen.egg-info

run:
	$(PYTHON) $(NAME) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(NAME) $(CONFIG)

clean:
	rm -rf $(REMOVE) $(BUILD_DIRS)

lint:
	$(VENV)flake8 .
	$(VENV)mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(VENV)flake8 .
	$(VENV)mypy . --strict

deps:
	$(PYTHON) -m venv .venv
	$(VENV)python -m pip install -r requirements.txt

build: deps
	$(VENV)python -m build --wheel --outdir .
	rm -rf $(BUILD_DIRS)

install: build
	$(VENV)python -m pip install --force-reinstall --no-deps $(PACKAGE)

.PHONY: run debug clean lint lint-strict deps build install