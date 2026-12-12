# Product Inventory Manager

A small full-stack product inventory application. The backend is a FastAPI REST API backed by PostgreSQL and SQLAlchemy; the frontend is a React interface for managing products.

## Features

- List and search products, with sortable product fields.
- Create, edit, and delete products.
- REST API endpoints for product CRUD operations.
- Seed a few sample products automatically when the database table is empty.

## Technology

- Python, FastAPI, Pydantic, SQLAlchemy
- PostgreSQL (via Psycopg)
- React 18 and Axios

## Requirements

- Python 3.10 or later
- Node.js and npm
- PostgreSQL

## Setup

### 1. Configure PostgreSQL

Create a PostgreSQL database, for example `fastapi_demo`, then set the connection URL in your shell. Replace the placeholders with your local PostgreSQL username, password, host, and database name. Do not commit credentials or put them in source files.

```bash
export DATABASE_URL='postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/fastapi_demo'
```

If the password contains reserved URL characters, URL-encode them.

### 2. Start the API

From the project root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API is available at `http://localhost:8000`. Interactive API documentation is at `http://localhost:8000/docs`.

### 3. Start the React frontend

In a second terminal, from the project root:

```bash
cd frontend
npm install
npm start
```

The frontend runs at `http://localhost:3000` and proxies API requests to `http://localhost:8000`.

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message |
| `GET` | `/products` | List all products |
| `GET` | `/products/{id}` | Get one product |
| `POST` | `/products` | Create a product |
| `PUT` | `/products/{id}` | Update a product |
| `DELETE` | `/products/{id}` | Delete a product |

Product fields: `id`, `name`, `description`, `price`, and `quantity`.

## Project layout

```text
.
├── database.py          # PostgreSQL connection and SQLAlchemy session
├── database_models.py   # SQLAlchemy table definitions
├── main.py              # FastAPI app and API endpoints
├── models.py            # Pydantic request/response model
├── requirements.txt     # Python dependencies
└── frontend/            # React application
```

## Notes

- Set `DATABASE_URL` in each terminal session before starting the API.
- The application creates the products table on startup and inserts sample data if the table is empty.
- The frontend currently targets the local API at `http://localhost:8000`.