"""Router Layer - REST Endpoints für Todos"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models import Todo, TodoCreate
from services.todo_service import TodoService


router = APIRouter(
    prefix="/todos",
    tags=["todos"]
)


def get_todo_service(db: Session = Depends(get_db)) -> TodoService:
    """Dependency Injection für TodoService"""
    return TodoService(db)


@router.get("", response_model=list[Todo])
def get_todos(
    skip: int = 0,
    limit: int = 100,
    service: TodoService = Depends(get_todo_service)
):
    """
    Hole alle Todos mit optionaler Pagination.

    - **skip**: Anzahl der zu überspringenden Todos (default: 0)
    - **limit**: Maximum Anzahl zurückzugebender Todos (default: 100)
    """
    return service.get_all_todos(skip=skip, limit=limit)


@router.get("/{todo_id}", response_model=Todo)
def get_todo(
    todo_id: int,
    service: TodoService = Depends(get_todo_service)
):
    """
    Hole ein spezifisches Todo by ID.

    - **todo_id**: Die ID des gewünschten Todos
    """
    return service.get_todo_by_id(todo_id)


@router.post("", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(
    todo: TodoCreate,
    service: TodoService = Depends(get_todo_service)
):
    """
    Erstelle ein neues Todo.

    - **title**: Titel des Todos (required)
    - **description**: Optionale Beschreibung
    - **done**: Status (default: false)
    """
    return service.create_todo(todo)


@router.put("/{todo_id}", response_model=Todo)
def update_todo(
    todo_id: int,
    todo_update: TodoCreate,
    service: TodoService = Depends(get_todo_service)
):
    """
    Update ein existierendes Todo.

    - **todo_id**: Die ID des zu aktualisierenden Todos
    - **title**: Neuer Titel
    - **description**: Neue Beschreibung
    - **done**: Neuer Status
    """
    return service.update_todo(todo_id, todo_update)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int,
    service: TodoService = Depends(get_todo_service)
):
    """
    Lösche ein Todo.

    - **todo_id**: Die ID des zu löschenden Todos
    """
    service.delete_todo(todo_id)
    return None


@router.get("/stats/count", response_model=dict)
def get_todo_count(service: TodoService = Depends(get_todo_service)):
    """
    Hole die Anzahl aller Todos.
    """
    count = service.get_todo_count()
    return {"count": count}
