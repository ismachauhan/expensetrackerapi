# Expense Tracker API

A RESTful expense-tracking backend built with **FastAPI**,
**SQLAlchemy**, and **PostgreSQL**. It supports user authentication,
personal expense management, spending analytics, and monthly budgets.

## Features

-   **Authentication:** user registration, password hashing, OAuth2
    password login, JWT access tokens, and protected endpoints.
-   **Expense management:** create, list, update, and delete expenses;
    search by title; filter by category and date range; sorting and
    pagination.
-   **Analytics:** total expenses, total/average/highest spending,
    category breakdown, and monthly spending summary.
-   **Budgets:** create, list, retrieve, update, and delete monthly
    budgets; view spending, remaining budget, and over-budget status.
-   **Automated tests:** pytest and FastAPI TestClient with a separate
    PostgreSQL test database.

## Tech Stack

Python · FastAPI · PostgreSQL · SQLAlchemy 2 · Pydantic · python-jose ·
Passlib · bcrypt · Uvicorn · Pytest · HTTPX

## Project Structure

``` text
app/
├── api/                 # Authentication, expenses, analytics, budgets
├── core/                # Application configuration
├── database/            # Engine, session, and database base
├── models/              # SQLAlchemy models
├── repositories/        # Database queries and persistence
├── schemas/             # Request and response validation
├── services/            # Application/business logic
├── utils/               # JWT, password hashing, dependencies
└── main.py              # FastAPI application

tests/
├── conftest.py
├── test_auth.py
├── test_expenses.py
├── test_analytics.py
└── test_budgets.py
```

## Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/ismachauhan/expensetrackerapi.git
cd expensetrackerapi
```

### 2. Create and activate a virtual environment

Windows PowerShell:

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` powershell
pip install -r requirements.txt
```

For development and testing:

``` powershell
pip install -r requirements-dev.txt
```

### 4. Create PostgreSQL databases

Create an application database and a separate test database, for
example:

-   `expense_tracker`
-   `expense_tracker_test`

### 5. Configure environment variables

Create a `.env` file in the project root:

``` env
DATABASE_URL=postgresql://YOUR_USER:YOUR_PASSWORD@localhost:5432/expense_tracker
SECRET_KEY=REPLACE_WITH_A_LONG_RANDOM_SECRET
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Use your own database credentials. Keep `.env` private and do not commit
it.

### 6. Run the application

``` powershell
python -m uvicorn app.main:app --reload
```

-   API root: http://127.0.0.1:8000/
-   Swagger UI: http://127.0.0.1:8000/docs
-   ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

Expense, analytics, and budget endpoints require a valid bearer access
token.

### Authentication

  Method   Endpoint           Description
  -------- ------------------ --------------------------------------
  POST     `/auth/register`   Register a user
  POST     `/auth/login`      Log in and receive a JWT
  GET      `/auth/me`         Get the authenticated user's profile

The login endpoint accepts OAuth2 password form fields. Enter the
registered email in the `username` field.

### Expenses

  --------------------------------------------------------------------------
  Method                  Endpoint                   Description
  ----------------------- -------------------------- -----------------------
  POST                    `/expenses/`               Create an expense

  GET                     `/expenses/`               List expenses with
                                                     filters, sorting, and
                                                     pagination

  PATCH                   `/expenses/{expense_id}`   Update an expense

  DELETE                  `/expenses/{expense_id}`   Delete an expense
  --------------------------------------------------------------------------

The listing endpoint supports `search`, `category`, `date_from`,
`date_to`, `sort_by` (`date`, `amount`, or `title`), `sort_order` (`asc`
or `desc`), `skip`, and `limit` (1--100).

### Analytics

  -----------------------------------------------------------------------
  Method                  Endpoint                Description
  ----------------------- ----------------------- -----------------------
  GET                     `/analytics/`           Retrieve the
                                                  authenticated user's
                                                  spending analytics

  -----------------------------------------------------------------------

### Budgets

  -------------------------------------------------------------------------------
  Method                  Endpoint                        Description
  ----------------------- ------------------------------- -----------------------
  POST                    `/budgets/`                     Create a monthly
                                                          category budget

  GET                     `/budgets/`                     List the user's budgets

  GET                     `/budgets/{budget_id}`          Retrieve a budget

  PATCH                   `/budgets/{budget_id}`          Update a budget amount

  DELETE                  `/budgets/{budget_id}`          Delete a budget

  GET                     `/budgets/{budget_id}/status`   View spending and
                                                          remaining budget
  -------------------------------------------------------------------------------

Provide the first day of the month as the budget's `month` value. A user
can have one budget for a given category and month.

## Authentication Flow

1.  Register through `POST /auth/register`.
2.  Log in through `POST /auth/login`.
3.  Copy the returned `access_token`.
4.  In Swagger UI, click **Authorize** and authenticate using the bearer
    token.
5.  Call protected endpoints.

## Running Tests

Configure `tests/conftest.py` to connect to your separate test database.
Never point the test fixture at a production database.

``` powershell
pytest -v
```

The test suite covers authentication, expense operations, access
restrictions, budgets, analytics, validation, and error handling.

## Architecture

-   **API layer (`app/api`):** HTTP routes and dependencies.
-   **Service layer (`app/services`):** application rules and workflow
    coordination.
-   **Repository layer (`app/repositories`):** database queries and
    persistence.
-   **Models (`app/models`):** SQLAlchemy tables and relationships.
-   **Schemas (`app/schemas`):** request validation and response shapes.
-   **Core, database, and utilities:** configuration, sessions, JWT
    handling, and password hashing.

## Security Notes

-   Keep `.env` out of version control.
-   Use a long, randomly generated `SECRET_KEY`.
-   Use separate development, test, and production databases.
-   Never publish database credentials, secret keys, or access tokens.
-   Set production secrets through your hosting provider's
    environment-variable settings.

## License

No license has been specified for this repository yet.
