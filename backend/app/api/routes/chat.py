import logging
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_chat_service, verify_token
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService

logger = logging.getLogger(__name__)
router = APIRouter(tags=["chat"], dependencies=[Depends(verify_token)])


@router.post("/chat", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    service: Annotated[ChatService, Depends(get_chat_service)],
) -> ChatResponse:
    try:
        reply = await service.reply(body.session_id, body.message, body.nickname)
    except Exception:
        logger.exception("Chat failed")
        raise HTTPException(
            status.HTTP_502_BAD_GATEWAY, "Buddy could not reach the language model"
        )
    return ChatResponse(session_id=body.session_id, reply=reply)
