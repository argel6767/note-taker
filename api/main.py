from contextlib import asynccontextmanager
from fastapi import FastAPI
from configs.db import database
from routers import notes, todo


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()


app = FastAPI(lifespan=lifespan)

app.include_router(notes.router)
app.include_router(todo.router)
