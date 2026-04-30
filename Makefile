.PHONY: test install clean

test:
	uv run pytest -v

install:
	uv sync

