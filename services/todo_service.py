"""Service Layer - Business Logic für Todos"""

from sqlalchemy.orm import Session
from models import Todo, TodoCreate
from repositories.todo_repository import TodoRepository
from exceptions import TodoNotFoundException


class TodoService:
    """Service für Todo Business Logic"""

    def __init__(self, db: Session):
        self.repository = TodoRepository(db)

    def get_all_todos(self, skip: int = 0, limit: int = 100) -> list[Todo]:
        """Hole alle Todos mit Pagination"""
        todos = self.repository.get_all(skip=skip, limit=limit)
        return [Todo.model_validate(todo) for todo in todos]

    def get_todo_by_id(self, todo_id: int) -> Todo:
        """Hole ein Todo by ID"""
        todo = self.repository.get_by_id(todo_id)
        if todo is None:
            raise TodoNotFoundException(todo_id)
        return Todo.model_validate(todo)

    def create_todo(self, todo_create: TodoCreate) -> Todo:
        """Erstelle ein neues Todo"""
        todo_data = todo_create.model_dump()
        db_todo = self.repository.create(todo_data)
        return Todo.model_validate(db_todo)

    def update_todo(self, todo_id: int, todo_update: TodoCreate) -> Todo:
        """Update ein existierendes Todo"""
        todo_data = todo_update.model_dump()
        db_todo = self.repository.update(todo_id, todo_data)
        if db_todo is None:
            raise TodoNotFoundException(todo_id)
        return Todo.model_validate(db_todo)

    def delete_todo(self, todo_id: int) -> None:
        """Lösche ein Todo"""
        success = self.repository.delete(todo_id)
        if not success:
            raise TodoNotFoundException(todo_id)

    def get_todo_count(self) -> int:
        """Zähle alle Todos"""
        return self.repository.count()
