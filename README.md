# TODO API

Eine moderne REST API für Todo-Management, gebaut mit FastAPI und PostgreSQL.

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
├── main.py              # FastAPI App & Endpoints
├── models.py            # Pydantic Models
├── requirements.txt     # Python Dependencies
├── docker-compose.yml   # Docker Services
├── .env                 # Environment Variables (nicht in Git!)
├── db-init/
│   └── init.sql        # Initiales DB-Schema
└── README.md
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
| GET | `/todos` | Alle Todos abrufen |
| GET | `/todos/{id}` | Einzelnes Todo abrufen |
| POST | `/todos` | Neues Todo erstellen |
| PUT | `/todos/{id}` | Todo aktualisieren |
| DELETE | `/todos/{id}` | Todo löschen |

## 🎯 Nächste Schritte

- [ ] SQLAlchemy ORM Integration
- [ ] Service Layer & Repository Pattern
- [ ] Unit Tests mit pytest
- [ ] Authentication (JWT)
- [ ] Docker Multi-stage Build für API
- [ ] CI/CD Pipeline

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
