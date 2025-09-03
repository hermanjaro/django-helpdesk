# Repository Guidelines

## Project Structure & Modules
- `src/helpdesk/`: Main Django app (models, views, templates, static, migrations).
- `tests/`: Django tests (`test_*.py`), helpers, fixtures.
- `demodesk/`: Lightweight demo site (SQLite DB, fixtures) for local runs.
- `standalone/`: Docker/dev assets (compose, Dockerfile, entrypoint).
- `docs/`: Sphinx docs; CI and metadata in `.github/`.

## Build, Test, and Development Commands
- `make develop`: Create venv with `uv`, install dev/test deps, install pre-commit.
- `make sync`: Re-sync environment with `pyproject.toml` groups.
- `make test`: Run Django test suite via `uv run quicktest.py`.
- `make format`: Auto-fix with Ruff (lint + format).
- `make checkformat`: Verify lint/format without changing files.
- Demo: `make rundemo` (migrates, loads fixtures, serves at `:8080`).
- Direct examples: `uv run quicktest.py -v 2 tests/test_api.py` or `uv run manage.py runserver`.

## Coding Style & Naming Conventions
- Python 3.9+; 4-space indents; max line length 120.
- Imports ordered by isort/Ruff; run `make format` before committing.
- Naming: modules and functions `snake_case`; classes `CamelCase`; tests `test_*.py`.
- Keep Django app code within `src/helpdesk/`; avoid cross-app imports when possible.

## Testing Guidelines
- Runner: Django `DiscoverRunner` via `quicktest.py`; SQLite DB configured.
- Location: tests live in `tests/` with descriptive test names.
- Coverage: configured in `.coveragerc` (targets `helpdesk/*`, excludes migrations).
- Recommended: use `factory_boy`, `freezegun` where applicable; add fixtures in `tests/test_files/`.

## Commit & Pull Request Guidelines
- Commits: short, imperative subject (≤72 chars), explain “what/why”. Reference issues/PRs (e.g., `Fix: … (#123)`).
- Before PR: `make checkformat && make test`; update docs or demo data if behavior changes.
- PRs: include description, linked issues, screenshots for UI changes, migration notes, and rollout/rollback steps.

## Security & Configuration Tips
- Never commit secrets or local DBs; use env vars. Example: `HELPDESK_IMAP_DEBUG_LEVEL=1` for IMAP debug.
- Demo credentials are seeded for local use only (`admin` / `Pa33w0rd`). Change in non-demo environments.
- Prefer `uv` workflows; do not edit generated files in `migrations/` manually.

