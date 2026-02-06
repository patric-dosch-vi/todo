# TODO API

Eine moderne REST API für Todo-Management, gebaut mit FastAPI und PostgreSQL, following **Repository + Service Layer Pattern**.

## ✨ Features

- ✅ **Clean Architecture** - Repository, Service & Router Layer Separation
- ✅ **PostgreSQL** - Persistent Storage mit SQLAlchemy ORM
- ✅ **Docker Compose** - PostgreSQL + pgAdmin für lokale Entwicklung
- ✅ **Type Safety** - Vollständige Type Hints mit Pydantic
- ✅ **Auto-Documentation** - Swagger UI & ReDoc
- ✅ **Dependency Injection** - FastAPI's DI System
- ✅ **Custom Exceptions** - Sauberes Error Handling

## 🏗️ Architektur

```
🔵 Router Layer    → HTTP Endpoints & Request Validation
    ↓
🟢 Service Layer   → Business Logic & Orchestration
    ↓
🟡 Repository Layer → Data Access & Database Queries
    ↓
💾 PostgreSQL      → Persistent Storage
```

**Siehe [ARCHITECTURE.md](ARCHITECTURE.md) für Details zur Architektur.**

## 🚀 Quick Start

### Voraussetzungen
- Python 3.11+
- Docker & Docker Compose

### 1. Datenbank starten

```bash
# PostgreSQL und pgAdmin starten
docker compose up -d

# Status prüfen
docker compose ps

# Logs anschauen
docker compose logs -f postgres
```

### 2. Python Dependencies installieren

```bash
# Virtual Environment erstellen (empfohlen)
python -m venv venv
source venv/bin/activate  # macOS/Linux
# oder: venv\Scripts\activate  # Windows

# Dependencies installieren
pip install -r requirements.txt
```

### 3. API starten

```bash
uvicorn main:app --reload
```

Die API läuft jetzt auf: **http://localhost:8000**

Swagger UI (interaktive Dokumentation): **http://localhost:8000/docs**

## 🐘 PostgreSQL Zugang

### Direkte Verbindung
- **Host:** localhost
- **Port:** 5432
- **User:** todouser
- **Password:** todopassword
- **Database:** tododb

**Connection String:**
```
postgresql://todouser:todopassword@localhost:5432/tododb
```

### pgAdmin (GUI)
pgAdmin ist unter **http://localhost:5050** verfügbar.

**Login:**
- Email: `admin@todo.com`
- Password: `admin`

**Server hinzufügen:**
1. Rechtsklick auf "Servers" → "Register" → "Server"
2. Tab "General": Name: `TODO PostgreSQL`
3. Tab "Connection":
   - Host: `postgres` (Docker-Netzwerk) oder `localhost` (von außen)
   - Port: `5432`
   - Username: `todouser`
   - Password: `todopassword`
   - Database: `tododb`

## 🐋 Docker Befehle

```bash
# Services starten
docker compose up -d

# Services stoppen
docker compose stop

# Services stoppen und löschen (Daten bleiben erhalten)
docker compose down

# Services stoppen, löschen UND Volumes löschen (Daten werden gelöscht!)
docker compose down -v

# Logs anschauen
docker compose logs -f

# Einzelnen Service neu starten
docker compose restart postgres
```

## 📁 Projekt-Struktur

```
todo-api/
├── main.py                      # FastAPI App Entry Point
├── database.py                  # SQLAlchemy Engine & Sessions
├── models.py                    # Pydantic & SQLAlchemy Models
├── exceptions.py                # Custom Exception Classes
├── routers/
│   └── todo_router.py          # 🔵 REST Endpoints
├── services/
│   └── todo_service.py         # 🟢 Business Logic
├── repositories/
│   └── todo_repository.py      # 🟡 Data Access Layer
├── db-init/
│   └── init.sql                # Initiales DB-Schema
├── docker-compose.yml           # Docker Services
├── .env                         # Environment Variables
├── requirements.txt             # Python Dependencies
├── README.md                    # Diese Datei
└── ARCHITECTURE.md              # Detaillierte Architektur-Dokumentation
```

## 🔧 Konfiguration

Alle Konfigurationen sind in der `.env` Datei. Diese sollte **nicht** in Git committed werden!

```env
POSTGRES_USER=todouser
POSTGRES_PASSWORD=todopassword
POSTGRES_DB=tododb
DATABASE_URL=postgresql://todouser:todopassword@localhost:5432/tododb
```

## 📝 API Endpoints

| Method | Endpoint | Beschreibung |
|--------|----------|--------------|
| GET | `/` | Health Check |
| GET | `/health` | Health Check für Monitoring |
| GET | `/todos` | Alle Todos abrufen (mit Pagination) |
| GET | `/todos/{id}` | Einzelnes Todo abrufen |
| POST | `/todos` | Neues Todo erstellen |
| PUT | `/todos/{id}` | Todo aktualisieren |
| DELETE | `/todos/{id}` | Todo löschen |
| GET | `/todos/stats/count` | Anzahl aller Todos |

## 🎯 Nächste Schritte

- [x] PostgreSQL Integration ✅
- [x] SQLAlchemy ORM ✅
- [x] Service Layer & Repository Pattern ✅
- [x] Docker Compose Setup ✅
- [ ] Unit Tests mit pytest
- [ ] Integration Tests
- [ ] Authentication (JWT)
- [ ] Docker Multi-stage Build für API
- [ ] CI/CD Pipeline
- [ ] Alembic Migrations

## 🛠️ Entwicklung

```bash
# Tests ausführen (wenn implementiert)
pytest

# Code Formatting
black .

# Linting
flake8
```

---
**Made with ❤️ and FastAPI**
