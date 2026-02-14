# Python virtual environment setup

VENV_DIR := .venv
PYTHON   := python3
PIP      := $(VENV_DIR)/bin/pip
PY       := $(VENV_DIR)/bin/python

.PHONY: venv install clean

# Create virtual environment
venv:
	$(PYTHON) -m venv $(VENV_DIR)
	$(PIP) install --upgrade pip setuptools wheel

# Install dependencies from requirements.txt
init:
	$(PIP) install -r requirements.txt

src:
	. $(VENV_DIR)/bin/activate

# Remove virtual environment
rmv:
	rm -rf $(VENV_DIR)
