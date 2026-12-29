import secrets
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, Header, HTTPException, status

from app.agents.buddy import build_buddy
from app.core.config import Settings, get_settings
from app.services.chat_service import ChatService


def verify_token(
    settings: Annotated[Settings, Depends(get_settings)],
    x_buddy_token: Annotated[str, Header()] = "",
) -> None:
    expected = settings.buddy_api_token.get_secret_value()
    if not secrets.compare_digest(x_buddy_token.encode(), expected.encode()):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token")


@lru_cache
def get_chat_service() -> ChatService:
    return ChatService(build_buddy(get_settings()))
