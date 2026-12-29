from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
# Provider SDKs read their API keys from the process environment
load_dotenv(ENV_FILE)


class Settings(BaseSettings):
    llm_model: str = Field(min_length=3)
    buddy_api_token: SecretStr
    buddy_name: str = "Buddy"
    llm_timeout_seconds: int = 30


@lru_cache
def get_settings() -> Settings:
    return Settings()
