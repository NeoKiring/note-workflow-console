.PHONY: install dev test lint format run

install:
	python -m pip install -U pip
	python -m pip install -e ".[dev]"

dev:
	uvicorn app.main:app --reload

test:
	pytest

lint:
	ruff check app tests

format:
	ruff format app tests
