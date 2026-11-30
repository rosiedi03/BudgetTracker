# Budgetly Frontend

React + TypeScript + Vite frontend for the BudgetTracker application.

## Requirements

- Node.js 18+ and npm
- FastAPI backend running at http://127.0.0.1:8000

## Run Locally

Start the backend using the instructions in backend/README.md.

From the frontend directory, run:

```bash
npm install
npm run dev
```

Open http://localhost:5173.

Register an account or log in to access the dashboard.

## Features

- User registration and login
- Token-based authentication
- Expense management
- Income management
- Monthly budget management
- Financial summaries and charts
- User-specific financial information

## Backend Integration

The frontend communicates with the FastAPI backend through REST API endpoints.

Vite proxies authentication, expenses, income, budgets, categories, reports, and health requests to the backend during local development.

Expenses, income, and monthly budgets are stored in the SQLite database instead of browser localStorage.

Authentication tokens are held in memory. Refreshing the page requires the user to log in again.

## Production API URL

For a separately hosted frontend, configure the .env file:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Replace the URL with the deployed backend address before building.

The backend must allow the frontend origin through CORS.

## Testing

```bash
npm run build
npm test
```

## Latest Verification — November 30, 2026

- Frontend build: Successful.
- Frontend automated tests: 3 passed.
- Authentication: Verified.
- Backend integration: Verified.
- Monthly budget persistence: Verified.
- User data isolation: Verified.
