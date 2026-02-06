# Architektur-Dokumentation: TODO API

## 🏗️ Projekt-Struktur

```
todo-api/
├── main.py                          # FastAPI App Entry Point (schlank)
├── database.py                      # SQLAlchemy Engine & Session Management
├── models.py                        # Pydantic & SQLAlchemy Models
├── exceptions.py                    # Custom Exception Classes
│
├── routers/                         # 🔵 Router Layer (Endpoints)
│   ├── __init__.py
│   └── todo_router.py              # REST Endpoints für Todos
│
├── services/                        # 🟢 Service Layer (Business Logic)
│   ├── __init__.py
│   └── todo_service.py             # Todo Business Logic
│
├── repositories/                    # 🟡 Repository Layer (Data Access)
│   ├── __init__.py
│   └── todo_repository.py          # Todo CRUD Operationen
│
├── db-init/
│   └── init.sql                    # Datenbank Initialisierung
├── docker-compose.yml               # PostgreSQL + pgAdmin
├── .env                            # Environment Variables
├── requirements.txt                # Python Dependencies
└── README.md                       # Projekt-Dokumentation
```

---

## 📐 Layer-Architektur

### Request Flow

```
HTTP Request
    ↓
🔵 Router Layer (todo_router.py)
    ↓ Dependency Injection
🟢 Service Layer (todo_service.py)
    ↓ Business Logic
🟡 Repository Layer (todo_repository.py)
    ↓ SQL Queries
💾 PostgreSQL Database
```

---

## 🔵 Router Layer (Controller)

**Verantwortlichkeit:**
- HTTP Request/Response Handling
- Request Validation (Pydantic)
- Dependency Injection
- API Documentation (OpenAPI/Swagger)

**Beispiel:**
```python
@router.get("/{todo_id}", response_model=Todo)
def get_todo(todo_id: int, service: TodoService = Depends(get_todo_service)):
    return service.get_todo_by_id(todo_id)
```

**Vorteile:**
- ✅ Dünne Controller - nur Routing-Logik
- ✅ Klare API-Dokumentation
- ✅ Einfach zu testen (Mock Service)

---

## 🟢 Service Layer (Business Logic)

**Verantwortlichkeit:**
- Business Logic & Rules
- Orchestrierung mehrerer Repositories
- Exception Handling
- Daten-Transformation (ORM → Pydantic)

**Beispiel:**
```python
def create_todo(self, todo_create: TodoCreate) -> Todo:
    todo_data = todo_create.model_dump()
    db_todo = self.repository.create(todo_data)
    return Todo.model_validate(db_todo)
```

**Vorteile:**
- ✅ Wiederverwendbare Business Logic
- ✅ Unabhängig von HTTP/FastAPI
- ✅ Einfach zu Unit-Testen
- ✅ Zentrale Fehlerbehandlung

---

## 🟡 Repository Layer (Data Access)

**Verantwortlichkeit:**
- CRUD Operationen
- SQLAlchemy Queries
- Datenbank-Transaktionen
- Datenbank-spezifische Logik

**Beispiel:**
```python
def get_by_id(self, todo_id: int) -> Optional[TodoModel]:
    return self.db.query(TodoModel).filter(TodoModel.id == todo_id).first()
```

**Vorteile:**
- ✅ Separation of Concerns
- ✅ Austauschbare Datenquelle
- ✅ Einfach zu mocken für Tests
- ✅ Single Responsibility

---

## 🎯 Vorteile dieser Architektur

### 1. **Testbarkeit**
```python
# Unit Test für Service (ohne DB)
def test_create_todo():
    mock_repo = Mock(TodoRepository)
    service = TodoService(mock_repo)
    # Test Business Logic isoliert
```

### 2. **Wartbarkeit**
- Klare Verantwortlichkeiten
- Jede Layer hat eine spezifische Aufgabe
- Änderungen an einem Layer beeinflussen andere nicht

### 3. **Erweiterbarkeit**
- Neue Endpoints einfach hinzufügen
- Business Logic zentral verwalten
- Datenbank-Layer austauschbar (z.B. MongoDB statt PostgreSQL)

### 4. **Wiederverwendbarkeit**
- Services können von mehreren Routern genutzt werden
- Repositories können von mehreren Services genutzt werden
- Business Logic ist HTTP-unabhängig

---

## 🆚 Vergleich: Vorher vs. Nachher

### ❌ Vorher (alles in main.py):
```python
@app.post("/todos", response_model=Todo, status_code=201)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = TodoModel(**todo.model_dump())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo
```

**Probleme:**
- Controller macht zu viel (DB-Logik + HTTP)
- Schwer zu testen
- Code-Duplikation
- Keine Wiederverwendbarkeit

### ✅ Nachher (Layer-Separation):
```python
# Router
@router.post("", response_model=Todo, status_code=201)
def create_todo(todo: TodoCreate, service: TodoService = Depends(get_todo_service)):
    return service.create_todo(todo)

# Service
def create_todo(self, todo_create: TodoCreate) -> Todo:
    todo_data = todo_create.model_dump()
    db_todo = self.repository.create(todo_data)
    return Todo.model_validate(db_todo)

# Repository
def create(self, todo_data: dict) -> TodoModel:
    db_todo = TodoModel(**todo_data)
    self.db.add(db_todo)
    self.db.commit()
    self.db.refresh(db_todo)
    return db_todo
```

**Vorteile:**
- ✅ Klare Trennung der Verantwortlichkeiten
- ✅ Jede Komponente einzeln testbar
- ✅ Wiederverwendbar
- ✅ Clean Code

---

## 🔧 Exception Handling

Custom Exceptions für bessere Fehlerbehandlung:

```python
# exceptions.py
class TodoNotFoundException(HTTPException):
    def __init__(self, todo_id: int):
        super().__init__(
            status_code=404,
            detail=f"Todo with id {todo_id} not found"
        )

# Verwendung im Service
def get_todo_by_id(self, todo_id: int) -> Todo:
    todo = self.repository.get_by_id(todo_id)
    if todo is None:
        raise TodoNotFoundException(todo_id)
    return Todo.model_validate(todo)
```

**Vorteile:**
- ✅ Zentrale Fehlerlogik
- ✅ Konsistente Fehlermeldungen
- ✅ Typsicher

---

## 🧪 Testing Strategy

### Unit Tests (Service Layer)
```python
def test_create_todo_service():
    mock_db = Mock()
    service = TodoService(mock_db)
    result = service.create_todo(TodoCreate(title="Test"))
    assert result.title == "Test"
```

### Integration Tests (Repository Layer)
```python
def test_create_todo_repository():
    db = TestingSessionLocal()
    repo = TodoRepository(db)
    todo = repo.create({"title": "Test", "done": False})
    assert todo.id is not None
```

### E2E Tests (API Layer)
```python
def test_create_todo_endpoint():
    response = client.post("/todos", json={"title": "Test"})
    assert response.status_code == 201
    assert response.json()["title"] == "Test"
```

---

## 🎓 Vergleich zu Java/Spring

| Java/Spring | FastAPI (diese App) |
|-------------|---------------------|
| `@RestController` | Router (todo_router.py) |
| `@Service` | Service (todo_service.py) |
| `@Repository` | Repository (todo_repository.py) |
| `@Entity` | SQLAlchemy Model (TodoModel) |
| DTO | Pydantic Model (Todo, TodoCreate) |
| JPA/Hibernate | SQLAlchemy ORM |
| `@Autowired` | `Depends()` Dependency Injection |
| Spring Boot Auto-Config | FastAPI + `Base.metadata.create_all()` |

---

## 📚 Weitere Verbesserungen (nächste Schritte)

1. **Unit Tests** mit pytest
2. **Alembic** für DB-Migrations
3. **Logging** (strukturiertes Logging mit loguru)
4. **Caching** (Redis für häufige Queries)
5. **Background Tasks** (Celery für async Operations)
6. **Authentication** (JWT Tokens)
7. **Rate Limiting** (slowapi)
8. **Monitoring** (Prometheus + Grafana)

---

**Made with ❤️ following Clean Code Principles**
