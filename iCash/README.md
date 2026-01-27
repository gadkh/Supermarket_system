# iCash Service

iCash is the backend service for the Supermarket System - a modern, FastAPI-based REST API that handles all core business logic for supermarket operations including purchases, consumer management, and administrative functions.

> 📦 **For Docker setup and running the full stack**, see the [main README](../README.md) in the Supermarket_system root directory.

## 🚀 Features

- **Authentication & Authorization** - Secure JWT-based authentication with admin access control
- **Purchase Management** - Handle and track supermarket purchases
- **Consumer Management** - Manage customer data and profiles
- **Manager Operations** - Administrative endpoints for store management
- **Health Monitoring** - Built-in health check endpoints
- **Async Database Operations** - High-performance async PostgreSQL integration

## 📋 Tech Stack

| Technology | Purpose |
|------------|---------|
| **FastAPI** | Modern, high-performance web framework |
| **PostgreSQL** | Relational database |
| **SQLAlchemy** | Async ORM for database operations |
| **Pydantic** | Data validation and settings management |
| **Uvicorn** | ASGI server |
| **Python 3.13** | Runtime environment |

## 📁 Project Structure

```
iCash/
├── main.py              # Application entry point
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker configuration
├── app/
│   ├── core/            # Core configurations
│   ├── db/              # Database models, sessions, and seeds
│   ├── routers/         # API route handlers
│   │   ├── auth.py      # Authentication endpoints
│   │   ├── health.py    # Health check endpoints
│   │   ├── manager.py   # Manager/admin endpoints
│   │   └── purchase.py  # Purchase endpoints
│   ├── schemas/         # Pydantic schemas
│   └── services/        # Business logic layer
│       ├── auth_service.py
│       ├── consumer_service.py
│       ├── health_service.py
│       ├── manager_service.py
│       └── purchase_service.py
├── data/                # Data files
└── tests/               # Test suite
    ├── conftest.py
    ├── test_auth_service.py
    ├── test_consumer_service.py
    ├── test_health_service.py
    ├── test_manager_service.py
    └── test_purchase_service.py
```

## ⚙️ Prerequisites

- **Python 3.13+**
- **PostgreSQL 15+** (running locally or via Docker)

## 🛠️ Local Development Setup

1. **Clone and navigate to the project:**
   ```bash
   cd iCash
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   
   Create a `.env` file or set these environment variables:
   ```bash
   export POSTGRES_USER=postgres
   export POSTGRES_PASSWORD=postgres
   export POSTGRES_DB=supermarket_db
   export POSTGRES_HOST=localhost
   export POSTGRES_PORT=5432
   export SECRET_KEY=your-secret-key-here
   export ALGORITHM=HS256
   export ACCESS_TOKEN_EXPIRE_MINUTES=60
   export ADMIN_USERNAME=admin
   export ADMIN_PASSWORD=admin123
   ```

5. **Start PostgreSQL database** (if not using Docker):
   ```bash
   # Make sure PostgreSQL is running with the configured credentials
   ```

6. **Run the application:**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

## 🌐 API Endpoints

Once running, the API is available at `http://localhost:8000`

### API Documentation

FastAPI provides interactive API documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Main Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Root endpoint - Hello World |
| `/auth/*` | - | Authentication routes |
| `/health/*` | GET | Health check endpoints |
| `/purchase/*` | - | Purchase management |
| `/manager/*` | - | Manager/admin operations |

## 🧪 Running Tests

The project uses **pytest** with **pytest-asyncio** for testing.

```bash
# Navigate to iCash directory
cd iCash

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_auth_service.py

# Run tests with coverage (if pytest-cov is installed)
pytest --cov=app tests/
```

## 🔐 Default Credentials

| Service | Username/Email | Password |
|---------|---------------|----------|
| **Admin Login** | admin | admin123 |
| **PostgreSQL** | postgres | postgres |

> ⚠️ **Warning**: Change these credentials in production!

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `POSTGRES_USER` | Database username | postgres |
| `POSTGRES_PASSWORD` | Database password | postgres |
| `POSTGRES_DB` | Database name | supermarket_db |
| `POSTGRES_HOST` | Database host | localhost |
| `POSTGRES_PORT` | Database port | 5432 |
| `SECRET_KEY` | JWT secret key | - |
| `ALGORITHM` | JWT algorithm | HS256 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry | 60 |
| `ADMIN_USERNAME` | Admin username | admin |
| `ADMIN_PASSWORD` | Admin password | admin123 |

## 📄 License

This project is part of the Supermarket System.
