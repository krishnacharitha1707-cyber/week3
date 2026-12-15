
.DEFAULT_GOAL := help

.PHONY: help install test lint format check

help:
	@echo "FleetSense Project Commands"
	@echo "---------------------------"
	@echo "make install - Install dependencies"
	@echo "make test    - Run pytest"
	@echo "make lint    - Run Ruff"
	@echo "make format  - Format Python files"
	@echo "make check   - Run all checks"

install:
	uv sync --locked

test:
	uv run pytest

lint:
	uv run ruff check .

format:
	uv run ruff format .

check: lint test
