# BudgetTracker

CSE350 – Budget Tracker Project

## Project Overview

BudgetTracker is a full-stack personal finance application that allows users to manage their income, expenses, monthly budgets, and spending reports.

The application provides secure user authentication, transaction management, financial summaries, and permanent data storage using SQLite.

## Technologies

### Backend
- Python 3.14
- FastAPI
- SQLAlchemy
- SQLite
- Pytest

### Frontend
- React
- TypeScript
- Vite
- Vitest

## Prerequisites

- Git
- uv (Python package manager)
- Node.js and npm

Install uv from https://docs.astral.sh/uv/getting-started/installation/

Install Node.js from https://nodejs.org/

## Installation

Clone the repository:

```bash
git clone https://github.com/rosiedi03/BudgetTracker.git
cd BudgetTracker
```

## Running the Backend

Open a terminal and run:

```bash
cd backend
uv sync
uv run fastapi dev
```

The backend will be available at:

- API: http://127.0.0.1:8000
- Swagger documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

Keep the backend terminal running.

## Running the Frontend

Open a second terminal from the BudgetTracker directory:

```bash
cd frontend
npm install
npm run dev
```

Open the application at:

http://localhost:5173

Both the backend and frontend must be running simultaneously.

Create an account or log in to access the dashboard.

## Main Features

- User registration and login
- Password hashing and token authentication
- Add, view, update, and delete expenses
- Add and view income
- Monthly budget management
- Spending by category
- Financial summaries
- User-specific data isolation
- Permanent SQLite data storage
- Interactive API documentation

## Backend Testing

From the backend directory:

```bash
uv run pytest -q
uv run ruff check
uv run ruff format --check
uv run pyright
```

## Frontend Testing

From the frontend directory:

```bash
npm test
npm run build
```

## Testing Results

Latest local verification: November 30, 2026.

| Verification | Result |
|---|---|
| Backend automated tests | 304 passed |
| Frontend automated tests | 3 passed |
| Backend linting | Passed |
| Backend formatting | Passed |
| Type checking | 0 errors, 0 warnings |
| Frontend production build | Successful |
| Database integrity | Passed |
| Data persistence after server restart | Verified |

## Database

The backend automatically creates the SQLite database during startup.

User accounts, expenses, income, and monthly budgets are stored permanently in the database.

Existing transaction tables are updated during initialization to support the additional transaction fields.

## Repository Structure

```text
BudgetTracker/
├── backend/
├── frontend/
├── docs/
│   └── qa/
├── budget-tracker-frontend.zip
├── .gitignore
└── README.md
```

The frontend/ directory contains the updated working frontend.

The original frontend ZIP is retained for reference and is not required to run the application.
