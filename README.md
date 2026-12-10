# Vault

Vault is a collection management application built around customizable collections and structured items.

Instead of relying on a fixed database schema for every type of content, Vault lets users define collections with their own fields. Items are then stored as structured data associated with those collections.

> **Status:** Work in progress. The backend implements the initial collection and item API, while the frontend is still under development.

## Tech Stack

### Frontend
- React 19
- TypeScript
- Vite
- React Router
- Lucide React

### Backend
- Python
- FastAPI
- SQLAlchemy 2.0 (async)
- Pydantic
- PostgreSQL
- `asyncpg`

## Project Structure

```text
vault/
├── backend/
│   └── app/
│       ├── api/          # FastAPI application and routes
│       ├── core/         # Configuration and database connection
│       ├── crud/         # Database operations
│       ├── models/       # SQLAlchemy models
│       └── schema/       # Pydantic schemas
├── frontend/
│   ├── public/
│   └── src/
│       ├── components/   # Reusable UI components
│       ├── pages/        # Application pages
│       ├── App.tsx
│       └── main.tsx
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11 or later
- Node.js and npm
- PostgreSQL

### 1. Clone the repository

```bash
git clone https://github.com/abdallahbz/vault.git
cd vault
```

### 2. Backend setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Install the backend dependencies:

```bash
pip install -r requirements.txt
```

Configure the backend environment in `backend/.env`:

```env
PROJECT_NAME=Vault

POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_DB=vault
```

Make sure the PostgreSQL database exists before starting the application.

Start the development server:

```bash
cd backend/app
uvicorn api.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 3. Frontend setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Vite will print the local development URL, usually:

```text
http://localhost:5173
```

## API Overview

The backend exposes endpoints for managing collections and their items.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/collections` | Retrieve all collections |
| `POST` | `/collection` | Create a collection |
| `GET` | `/collections/{collection_id}` | Retrieve a collection and its fields |
| `DELETE` | `/collections/{collection_id}` | Delete a collection |
| `POST` | `/collections/{collection_id}/item` | Add an item to a collection |
| `GET` | `/collections/{collection_id}/items` | Retrieve a collection's items |
| `DELETE` | `/collections/{item_id}` | Delete an item |

### Creating a collection

Example request:

```json
{
  "name": "Books",
  "fields": [
    {
      "name": "title",
      "type": "string"
    },
    {
      "name": "pages",
      "type": "integer"
    },
    {
      "name": "rating",
      "type": "float"
    }
  ]
}
```

Each collection has its own field definitions. Items store their values in a JSONB column, allowing different collections to have different data structures.

## Data Model

The backend currently uses three main entities:

- **Collection:** Represents a user-defined collection.
- **CollectionField:** Defines a field belonging to a collection, including its name and type.
- **Item:** Stores an item's values as JSONB and associates it with a collection.

The relationships are managed through SQLAlchemy, with cascading deletion configured for a collection's fields and items.

## Current Features

- Create and retrieve collections.
- Define custom fields when creating a collection.
- Retrieve collection details and field definitions.
- Store items as JSONB data.
- Retrieve items belonging to a collection.
- Delete collections and items.
- Navigate between content categories in the frontend.

## Development Notes

Vault is still evolving. The current frontend contains the navigation structure and initial page scaffolding; most category pages and the complete collection-management interface have not yet been implemented.

Database migrations and automated schema initialization are also not included in the current project.

---

## License

No license has been specified yet.