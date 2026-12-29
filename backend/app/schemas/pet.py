from typing import Literal

from pydantic import BaseModel, Field


class PetState(BaseModel):
    """What the desktop face should be doing right now."""

    state: Literal["off", "sleeping", "listening", "thinking", "speaking"] = "off"
    bubble: str = Field(default="", max_length=4000)
    name: str = Field(default="Buddy", max_length=24)
