# AGENTS.md

## Cursor Cloud specific instructions

This is a minimal Python library (`myproject`) with no external service dependencies.

### Key commands

All tool binaries are in `~/.local/bin`; ensure it is on `PATH` (the update script handles this via `pip install --user`).

| Task | Command |
|---|---|
| Install deps | `pip install -e ".[dev]"` |
| Lint (ruff) | `ruff check src/ tests/` |
| Format check | `ruff format --check src/ tests/` |
| Type check | `mypy src/` |
| Tests | `pytest` (config in `pyproject.toml`) |
| Tests + coverage | `pytest --cov=myproject --cov-report=term-missing` |
| Run application | `python3 -m myproject.main` |

### Gotchas

- The system provides `python3` (not `python`). Always use `python3` explicitly.
- Pre-commit hooks are configured in `.pre-commit-config.yaml` (ruff, mypy, whitespace checks). Install with `pre-commit install` if needed.
