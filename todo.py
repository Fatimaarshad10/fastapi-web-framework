# pydhantic Schema and Validation
from enum import IntEnum
from typing import List , Optional
from pydantic import BaseModel , Field

from fastapi import FastAPI , HTTPException
api = FastAPI()

# message and status code for use httpEsception

# schema 
class Priority(IntEnum):
    LOW=3 
    MEDIUM=2
    HIGH=1 

class TodoBase(BaseModel):
    name : str = Field(..., min_length=3 , max_length=512, description= 'Name of the todo')
    description: str=Field(..., description='Description of the todo')
    priority : Priority=Field(default=Priority.LOW , description='Priority of the todo')

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id : int = Field(..., description='Unique identifier of the todo')

class TodoUpdate(BaseModel):
    name : Optional[str] = Field(None, min_length=3 , max_length=512, description= 'Name of the todo')
    description: Optional[str]=Field(None, description='Description of the todo')
    priority : Optional[Priority]=Field(None , description='Priority of the todo')






all_todos = [
    Todo(id = 1 , name ='Sports' , description= 'Go to the gym' , priority = Priority.HIGH),
    Todo(id = 2 , name ='Read' , description= 'Read 10 pages' , priority = Priority.MEDIUM),
    Todo(id = 3 , name ='Shop' , description= 'Go shopping' , priority = Priority.LOW),
    Todo(id = 4 , name ='Study' , description= 'Study for exam' , priority = Priority.MEDIUM),
    Todo(id = 5 , name ='Meditate' , description= 'Meditate 20 minutes' , priority = Priority.LOW),
]

# Get , Post , Put , Delete 

@api.get('/')
def index():
    return {"Message" : "Hello World"}

# calculation perform only then it's cpu bond we use sync

@api.get('/calculation')
def calculation():
    # do some heavy calculation
    pass 
    return ""

@api.get('/getdata')
async def get_data_from_db():
    # await request
    pass
    return ""

# path parameter
@api.get('/todo/{id}', response_model= Todo)
def get_todo(id : int):
    for todo in all_todos:
        if todo.id == id:
            return todo
    raise HTTPException(status_code=404 , detail= 'Todo not found')
# query parameter 
# localhost:4000/todos?first_no=3
@api.get('/todos' , response_model=List[Todo])
def get_todos(first_no: int = None):
    if first_no:
        return all_todos[:first_no]
    else:
        return all_todos
    
    


@api.post('/todo' , response_model=Todo)
def create_todo(todo : TodoCreate):
    new_todo_id = max(todo.id for todo in all_todos) + 1
    new_todo = Todo(
        id = new_todo_id , 
        name = todo.name , 
        description= todo.description,
        priority= todo.priority)
    all_todos.append(new_todo)
    return new_todo

@api.put('/todo/{id}' , response_model=Todo)
def update_todo(id : int , updated_todo : TodoUpdate):
    for todo in all_todos:
        if todo.id == id:
            if updated_todo.name is not None:
                todo.name = updated_todo.name
            if updated_todo.description is not None:
                todo.description = updated_todo.description,
            if updated_todo.priority is not None:
                todo.priority= updated_todo.priority
            return todo
    raise HTTPException(status_code=404 , detail= 'Todo not found')


@api.delete('/todo/{id}' , response_model=Todo)
def delete_todo(id : int):
    for index , todo in enumerate(all_todos):
        if todo.id == id:
            delete_todo = all_todos.pop(index)
            return delete_todo
    raise HTTPException(status_code=404 , detail= 'Todo not found')