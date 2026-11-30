# Budget Tracker — Backend

FastAPI backend for the Budget Tracker app. Dependencies and the Python version are managed with [uv](https://docs.astral.sh/uv/).

## Prerequisites

- **uv**: install it with your package manager or by following the [installation guide](https://docs.astral.sh/uv/getting-started/installation/).
- **Python 3.14**: you don't need to install it yourself. uv reads `.python-version` and downloads the correct interpreter automatically.

## Setup

Run every command below from this `backend/` directory.

```sh
uv sync
```

This creates a `.venv/` virtual environment and installs all dependencies, including dev tools like pytest, at the exact versions pinned in `uv.lock`. You don't need to activate the venv. Prefix commands with `uv run` and they'll use it automatically.

## Running the server

```sh
uv run fastapi dev
```

The app's location (`budgettracker.main:app`) is set in `pyproject.toml` under `[tool.fastapi]`, so you don't need to pass a path. Dev mode auto-reloads when you save a file.

Once it's running:

- API base URL: http://127.0.0.1:8000
- Interactive API docs (Swagger UI): http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

The API base URL does not have a root endpoint. The health endpoint returns `{"status":"running"}` when the server is operational.

## API conventions (for frontend work)

The interactive docs at `/docs` list every endpoint and field.

- **Money:** Requests accept a string or a number (`"12.50"` or `12.5`), but amounts must be positive, at most `99999999.99`, and have no fractions of a cent. Monetary values are stored as integer cents in the database. Budget and report responses use decimal strings, while expense and income responses use JSON numbers.
- **Percentages:** Percentages are JSON numbers rounded to one decimal place: `45.5`. Shares under 0.05% round to `0.0`. If a percentage is `0.0` but its matching amount isn't zero, display it as `<0.1%`. Rounded percentages may not add up to exactly 100.
- **Authentication:** Protected endpoints require a valid Bearer token obtained through the login endpoint.
- **Categories:** Expense categories must match an existing category in the database.

## Tests and checks

Run all four before committing; each should finish with no errors.

```sh
uv run pytest
uv run ruff check
uv run ruff format --check
uv run pyright
```

Lint and type-checker settings live in `pyproject.toml` under `[tool.ruff]` and `[tool.pyright]`. The first `pyright` run may download its own copy of Node.js, so it may require internet access.

### Latest Verification — November 30, 2026

| Verification | Result |
|---|---|
| Backend automated tests | 304 passed |
| Ruff linting | Passed |
| Ruff formatting | Passed |
| Pyright | 0 errors, 0 warnings |
| SQLite integrity check | Passed |
| Data persistence after restart | Verified |
| User data isolation | Verified |
| Health endpoint | 200 OK |

## Managing dependencies

Don't use `pip install`. Use uv so `pyproject.toml` and `uv.lock` stay in sync:

```sh
uv add <package>
uv add --dev <package>
uv remove <package>
```

Commit both `pyproject.toml` and `uv.lock` after changing dependencies. Teammates then run `uv sync` to pick up the changes.

## Project layout

```text
backend/
├── pyproject.toml          # project metadata, dependencies, tool config
├── uv.lock                 # pinned dependency versions
├── src/
│   └── budgettracker/
│       ├── main.py         # creates the app; startup, middleware, router wiring
│       ├── db.py           # database engine, sessions, startup setup
│       ├── models.py       # database tables (SQLAlchemy models)
│       ├── deps.py         # shared endpoint dependencies (current user)
│       ├── budgets.py      # saving and looking up monthly budgets
│       ├── reports.py      # report calculations
│       ├── schemas/        # request and response validation
│       └── routers/        # API endpoints
└── tests/
    ├── conftest.py         # shared test fixtures
    ├── helpers.py          # shared constants and types
    └── test_qa_acceptance.py
```

## Database

The database is a SQLite file, `budgettracker.db`, created in the directory you start the server from.

Set `BUDGETTRACKER_DATABASE_URL` to use a different location.

User accounts, authentication tokens, expenses, income, categories, and monthly budgets are stored in the database.

During startup, the backend creates missing tables, seeds default categories, and adds the source and payer columns to existing transaction tables when necessary. Existing data is preserved.

Do not delete the database unless you intentionally want to reset the application. Future schema changes may require additional migration steps.

Code lives in an installable package under `src/`, so imports use the package name, for example `from budgettracker.main import app`.
