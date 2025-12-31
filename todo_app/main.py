from fastapi import FastAPI,HTTPException
from database import engine
import models
from sqlalchemy.orm import Session
from fastapi import Depends
from database import SessionLocal
from schemas import TodoCreate,TodoResponse,TodoUpdate
from models import Todo


app=FastAPI(title="ToDo API")
models.Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message":"ToDo API Running"}

@app.post("/todos",response_model=TodoResponse)
def create_todo(todo:TodoCreate,db:Session=Depends(get_db)):
    new_todo=Todo(
        title=todo.title,
        completed=False
    )
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@app.get("/todos",response_model=list[TodoResponse])
def get_todos(db:Session=Depends(get_db)):
    todos=db.query(Todo).all()
    return todos

@app.put("/todos/{todo_id}", response_model=TodoResponse)
def todo_update(todo_id: int, todo: TodoUpdate):
    db = SessionLocal()

    db_todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    if todo.title is not None:
        db_todo.title = todo.title

    if todo.completed is not None:
        db_todo.completed = todo.completed

    db.commit()
    db.refresh(db_todo)

    return db_todo


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    db.delete(todo)
    db.commit()

    return {"message": "Todo deleted successfully"}