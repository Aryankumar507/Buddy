from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.deps import get_chat_service
from app.api.routes import chat, health


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_chat_service()  # fail at startup if the config is wrong
    yield


app = FastAPI(title="Buddy API", version="0.1.0", lifespan=lifespan)
app.include_router(health.router, prefix="/api/v1")
app.include_router(chat.router, prefix="/api/v1")
