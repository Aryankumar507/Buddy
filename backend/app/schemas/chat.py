from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    session_id: str = Field(min_length=1, max_length=64, pattern=r"^[A-Za-z0-9_-]+$")
    message: str = Field(min_length=1, max_length=4000)
    # Letters, digits, spaces, apostrophes and hyphens only: it goes into the prompt
    nickname: str | None = Field(default=None, pattern=r"^[^\W\d_][\w '-]{0,23}$")


class ChatResponse(BaseModel):
    session_id: str
    reply: str


class HealthResponse(BaseModel):
    status: str = "ok"
