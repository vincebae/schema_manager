.PHONY: run test clean

run:
	.venv/bin/python -m schema.main

test:
	.venv/bin/pytest -v

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name .pytest_cache -exec rm -rf {} +
