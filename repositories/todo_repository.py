"""Repository Layer - Data Access für Todos"""

from typing import Optional
from sqlalchemy.orm import Session
from models import TodoModel


class TodoRepository:
    """Repository für Todo CRUD Operationen"""

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> list[TodoModel]:
        """Hole alle Todos mit Pagination"""
        return self.db.query(TodoModel).offset(skip).limit(limit).all()  # type: ignore[return-value]

    def get_by_id(self, todo_id: int) -> Optional[TodoModel]:
        """Hole ein Todo by ID"""
        return self.db.query(TodoModel).filter(TodoModel.id == todo_id).first()

    def create(self, todo_data: dict) -> TodoModel:
        """Erstelle ein neues Todo"""
        db_todo = TodoModel(**todo_data)
        self.db.add(db_todo)
        self.db.commit()
        self.db.refresh(db_todo)
        return db_todo

    def update(self, todo_id: int, todo_data: dict) -> Optional[TodoModel]:
        """Update ein existierendes Todo"""
        db_todo = self.get_by_id(todo_id)
        if db_todo is None:
            return None

        for key, value in todo_data.items():
            setattr(db_todo, key, value)

        self.db.commit()
        self.db.refresh(db_todo)
        return db_todo

    def delete(self, todo_id: int) -> bool:
        """Lösche ein Todo"""
        db_todo = self.get_by_id(todo_id)
        if db_todo is None:
            return False

        self.db.delete(db_todo)
        self.db.commit()
        return True

    def exists(self, todo_id: int) -> bool:
        """Prüfe ob ein Todo existiert"""
        return self.get_by_id(todo_id) is not None

    def count(self) -> int:
        """Zähle alle Todos"""
        return self.db.query(TodoModel).count()
