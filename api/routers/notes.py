import datetime

from fastapi import APIRouter

from configs.db import database
from configs.models import notes, NewNote, NoteDto, convert_note_entity_to_dto

router = APIRouter()
@router.get("/notes")
async def get_notes() -> list[NoteDto]:
    query = notes.select()
    entities =  await database.fetch_all(query)
    dto = []
    for entity in entities:
        dto.append(convert_note_entity_to_dto(entity))
    return dto

@router.get("/notes/{note_id}")
async def get_note(note_id: int) -> NoteDto:
    query = notes.select().where(notes.c.id == note_id)
    entity = await database.fetch_one(query)
    return convert_note_entity_to_dto(entity)

@router.delete("/notes/{note_id}")
async def delete_note(note_id: int) -> None:
    query = notes.delete().where(notes.c.id == note_id)
    entity = await database.fetch_one(query)
    return convert_note_entity_to_dto(entity)

@router.put("/notes/{note_id}")
async def update_note(note_id: int, note: NoteDto) -> NoteDto:
    query = (
        notes.update()
        .where(notes.c.id == note_id)
        .values(text=note.text, date=datetime.datetime.now())
        .returning(notes)
    )
    entity = await database.fetch_one(query)
    return convert_note_entity_to_dto(entity)

@router.post("/notes")
async def create_note(note: NewNote) -> NoteDto:
    query = notes.insert().values(text=note.text, date=datetime.datetime.now()).returning(notes)
    entity = await database.fetch_one(query)
    return convert_note_entity_to_dto(entity)
