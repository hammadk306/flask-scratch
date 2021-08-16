# flask-scratch

Minimal Flask notes API with explicit validation.

## Scope

App factory, SQLite persistence, JSON response contracts, bounded request size and local tests. A small scratch project, not a hardened multi-user service.

## Layout

```text
.github/workflows/ci.yml
pyproject.toml
src/flask_scratch/__init__.py
src/flask_scratch/__main__.py
src/flask_scratch/core.py
tests/test_core.py
```

## Run locally

Requires Python 3.11+. Create a virtual environment, activate it, then run:

```sh
python -m pip install -e ".[test]"
python -m flask_scratch
python -m pytest -q
```

## Verification and limitations

Flask is not installed in the verification container; run the included tests after installing dependencies. This local demo has no authentication and must not be publicly exposed.

Verification command:

```sh
python -m pytest -q
```

**Local verification:** Not run: Flask dependency unavailable. See the limitations above for checks that require another runtime or service.

Project status: local portfolio project / reference implementation.
