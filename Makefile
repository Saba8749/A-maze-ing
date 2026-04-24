PYTHON		:= python3.10
VENV_DIR	:= .venv

all: install run

test:
	@$(PYTHON) -m pytest 

venv:
	@if [ ! -d .venv ]; then \
		$(PYTHON) -m venv $(VENV_DIR); \
	fi
	@if [ -d .venv ]; then \
		. $(VENV_DIR)/bin/activate; \
	fi

install: venv
	@$(PYTHON) -m pip install -r requirements.txt

run:
	@$(PYTHON) a_maze_ing.py config.txt || true

debug:
	@$(PYTHON) -m pdb a_maze_ing.py config.txt || true

clean:
	rm -rf .venv/
	rm -rf __pycache__/
	rm -rf .mypy_cache/

lint:
	@$(PYTHON) -m flake8 --exclude=.venv .
	@$(PYTHON) -m mypy --warn-return-any --warn-unused-ignores \
	--ignore-missing-imports --disallow-untyped-defs \
	--check-untyped-defs .

lint-strict:
	@$(PYTHON) -m flake8 .
	@$(PYTHON) -m mypy . --strict

.PHONY: all test venv install run debug clean lint lint-strict