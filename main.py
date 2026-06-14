from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Todos(BaseModel):
    name: str
    description: str
    completed: bool = False

class UpdateTodo(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    

todos = {}
next_id = 1

@app.get('/todos')
async def get_todos():
    return todos

@app.get('/todos/{todo_id}')
async def get_todo_by_id(todo_id: int):
    if todo_id not in todos:
        raise HTTPException(status_code = 404, detail="Todo not found.")
    return todos[todo_id]

@app.post('/todos')
async def create_todo(todo: Todos):
    global next_id
    todos[next_id] = todo.model_dump()
    todo_id = next_id
    next_id += 1
    return {"message": "Todo created.", "id": todo_id}

@app.patch('/todos/{todo_id}')
async def change_todo(todo_id: int, todo: UpdateTodo):
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="Todo not found.")
    update_data = todo.model_dump(exclude_unset = True)
    todos[todo_id].update(update_data)
    return {"message": "Todo updated."}

@app.delete('/todos/{todo_id}')
async def delete_todo(todo_id: int):
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail='Todo not found.')
    del todos[todo_id]
    return {'message': f'Todo {todo_id} deleted.'}
