from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker,declarative_base,Session
from sqlalchemy import Column,Integer,String

app=FastAPI()

DATABASE_URL = "sqlite:///./test.db"

engine= create_engine (
    DATABASE_URL,
    connect_args={"check_same_thread":False})


sessionLocal= sessionmaker(bind=engine)

Base=declarative_base()

class Todo(Base):
    __tablename__ = "todos"

    id=Column(Integer, primary_key=True, index=True)
    title=Column(String)
    completed=Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")

def home(db: Session = Depends(get_db)):
    return{
        "message": "DB connected fine"
    }

#CREATE FROM CURD OPERATION
@app.post("/todos")
def create_todos (title:str,db:Session= Depends(get_db)):
    todo = Todo(title=title,completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    
    return {
        "message":"Todo Created",
        "data": todo
    }

#READ FROM CURD OPERATION 
@app.get("/todos")
def get_todos(db:Session=Depends(get_db)):
    todos = db.query(Todo).all()

    return{
        "Total":len(todos),
        "data":todos
    }

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()

    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")
    return todo

#UPDATE FROM CURD OPERATION
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,title:str,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()

    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")

    todo.title=title
    db.commit()
    db.refresh(todo)

    return {
        "message":"Todo Updated",
        "data":todo
    }

#DELETE FROM CURD OPERATION
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()

    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")
    
    db.delete(todo)
    db.commit()

    return {
        "message":"Todo Deleted",
        
    }