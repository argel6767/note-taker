from fastapi import APIRouter
from  configs.db import database
from configs.models import todo_tasks, NewTodo, TodoDto, convert_todo_entity_to_dto
import datetime

router = APIRouter()

@router.get("/todos")
async def get_todos() -> list[TodoDto]:
    query = todo_tasks.select()
    entities = await database.fetch_all(query)
    dto = []
    for entity in entities:
        dto.append(convert_todo_entity_to_dto(entity))
    return dto

@router.get("/todos/{todo_id}")
async def get_todo(todo_id: int) -> TodoDto:
    query = todo_tasks.select().where(todo_tasks.c.id == todo_id)
    entity = await database.fetch_one(query)
    return convert_todo_entity_to_dto(entity)

@router.put("/todos")
async def update_todo(update_task: TodoDto) -> TodoDto:
    query = todo_tasks.update().where(todo_tasks.c.id == update_task.id).values(text=update_task.text, notes=update_task.note, status=update_task.status).returning(todo_tasks.c.id)
    entity = await database.fetch_one(query)
    return convert_todo_entity_to_dto(entity)

@router.post("/todos")
async def create_todo(todo: NewTodo) -> TodoDto:
    query = todo_tasks.insert().values(text=todo.text, note=todo.note, date=datetime.datetime.now(), status=todo.status).returning(todo_tasks)
    entity = await database.fetch_one(query)
    return convert_todo_entity_to_dto(entity)


@router.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    query = todo_tasks.delete().where(todo_tasks.c.id == todo_id)
    return await database.execute(query)