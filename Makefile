.PHONY: help install test test-ui test-api test-all lint clean

help:
	@echo "Available commands:"
	@echo "  install    - Install dependencies"
	@echo "  test       - Run all tests"
	@echo "  test-ui    - Run UI tests only"
	@echo "  test-api   - Run API tests only"
	@echo "  test-all   - Run all tests with Allure"
	@echo "  lint       - Run flake8"
	@echo "  clean      - Clean cache files"

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

test-ui:
	pytest tests/test_ui.py -v -m ui

test-api:
	pytest tests/test_api.py -v -m api

test-all:
	pytest tests/ -v --alluredir=allure-results

lint:
	flake8 . --count --statistics --show-source --max-line-length=120

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete