# Supermarket System

A complete supermarket management system with a FastAPI backend (iCash) and a modern web frontend (iCash-UI).

## 🏗️ Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   iCash-UI  │────▶│    iCash    │────▶│  PostgreSQL │
│   (nginx)   │     │  (FastAPI)  │     │     (DB)    │
│  Port 3000  │     │  Port 8000  │     │  Port 5432  │
└─────────────┘     └─────────────┘     └─────────────┘
                                              │
                                              ▼
                                        ┌─────────────┐
                                        │   pgAdmin   │
                                        │  Port 5050  │
                                        └─────────────┘
```

## 📋 Services

| Service | Description | Port |
|---------|-------------|------|
| **iCash** | FastAPI backend API | 8000 |
| **iCash-UI** | Frontend (Nginx) | 3000 |
| **PostgreSQL** | Database | 5432 |
| **pgAdmin** | Database Admin UI | 5050 |

## 📚 Documentation

For detailed information about each service, see their respective README files:

- **[iCash Backend](./iCash/README.md)** - FastAPI service documentation, local development setup, API endpoints, and testing
- **[iCash-UI Frontend](./iCash-UI/README.md)** - Frontend application documentation

## ⚙️ Prerequisites

- **Docker** - [Install Docker](https://docs.docker.com/get-docker/)
- **Docker Compose** - Included with Docker Desktop

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone <repository-url>
cd Supermarket_system
```

### 2. Start all services
```bash
docker-compose up -d
```

### 3. Access the application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc
- **pgAdmin**: http://localhost:5050

## 🐳 Docker Commands

### Start Services
```bash
# Start all services in background
docker-compose up -d

# Start with logs
docker-compose up

# Start specific service
docker-compose up -d app
```

### Stop Services
```bash
# Stop all services
docker-compose down

# Stop and remove volumes (clears database)
docker-compose down -v
```

### Build & Rebuild
```bash
# Build images
docker-compose build

# Rebuild and restart
docker-compose up -d --build

# Force rebuild without cache
docker-compose build --no-cache
```

## 🔐 Default Credentials

| Service | Username/Email | Password |
|---------|---------------|----------|
| **Admin Login** | admin | admin123 |
| **pgAdmin** | admin@gmail.com | admin123456 |
| **PostgreSQL** | postgres | postgres |

> ⚠️ **Warning**: Change these credentials before deploying to production!

## 🌐 Connecting to pgAdmin

1. Open http://localhost:5050
2. Login with `admin@gmail.com` / `admin123456`
3. Add a new server:
   - **Host**: `db`
   - **Port**: `5432`
   - **Username**: `postgres`
   - **Password**: `postgres`
   - **Database**: `supermarket_db`

## 📝 Environment Variables

The following environment variables are configured in `docker-compose.yml`:

| Variable | Service | Default Value |
|----------|---------|---------------|
| `POSTGRES_USER` | db, app | postgres |
| `POSTGRES_PASSWORD` | db, app | postgres |
| `POSTGRES_DB` | db, app | supermarket_db |
| `POSTGRES_HOST` | app | db |
| `POSTGRES_PORT` | app | 5432 |
| `SECRET_KEY` | app | (auto-generated) |
| `ALGORITHM` | app | HS256 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | app | 60 |
| `ADMIN_USERNAME` | app | admin |
| `ADMIN_PASSWORD` | app | admin123 |

## 📄 License

This project is part of the Supermarket System.
