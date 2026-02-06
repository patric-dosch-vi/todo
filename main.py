from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from models import Todo, TodoCreate, TodoModel
from database import get_db, engine, Base
from typing import List

# Erstelle alle Tabellen (falls sie noch nicht existieren)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="TODO API", version="2.0.0")

# Konstanten
TODO_NOT_FOUND = "Todo not found"


@app.get("/")
async def root():
    return {"message": "TODO API is running with PostgreSQL! 🚀 Check /docs for Swagger UI"}


@app.get("/todos", response_model=List[Todo])
def get_todos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all todos"""
    todos = db.query(TodoModel).offset(skip).limit(limit).all()
    return todos


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    """Get a specific todo by ID"""
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail=TODO_NOT_FOUND)
    return todo


@app.post("/todos", response_model=Todo, status_code=201)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    """Create a new todo"""
    db_todo = TodoModel(**todo.model_dump())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_update: TodoCreate, db: Session = Depends(get_db)):
    """Update a todo"""
    db_todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if db_todo is None:
        raise HTTPException(status_code=404, detail=TODO_NOT_FOUND)

    # Update Felder
    for key, value in todo_update.model_dump().items():
        setattr(db_todo, key, value)

    db.commit()
    db.refresh(db_todo)
    return db_todo


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """Delete a todo"""
    db_todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if db_todo is None:
        raise HTTPException(status_code=404, detail=TODO_NOT_FOUND)

    db.delete(db_todo)
    db.commit()
    return None
