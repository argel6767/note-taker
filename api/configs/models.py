import datetime

import sqlalchemy
from pydantic import BaseModel
from configs.db import engine

metadata = sqlalchemy.MetaData()
notes = sqlalchemy.Table(
    "notes",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("text", sqlalchemy.String),
    sqlalchemy.Column("date", sqlalchemy.DateTime),
)

todo_tasks = sqlalchemy.Table(
    "todo_tasks",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("text", sqlalchemy.String),
    sqlalchemy.Column("date", sqlalchemy.DateTime),
    sqlalchemy.Column("note", sqlalchemy.String),
    sqlalchemy.Column("status", sqlalchemy.String),
)

metadata.create_all(engine)

class NewNote(BaseModel):
    text: str

class NewTodo(BaseModel):
    text: str
    note: str
    status: str

class NoteDto(BaseModel):
    id: int
    text: str
    date: datetime.datetime

class TodoDto(BaseModel):
    id: int
    text: str
    note: str
    status: str
    date: datetime.datetime

def convert_note_entity_to_dto(entity):
    return NoteDto(id=entity.id, text=entity.text, date=entity.date)

def convert_todo_entity_to_dto(entity):
    return TodoDto(
        id=entity.id,
        text=entity.text,
        note=entity.note,
        status=entity.status,
        date=entity.date,
    )