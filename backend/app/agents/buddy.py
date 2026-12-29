from langgraph.prebuilt import create_react_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from app.agents.prompts import BUDDY_PROMPT
from app.core.config import Settings


def build_buddy(settings: Settings):
    """Main agent. Sub-agents get added to `tools` from Day 3."""
    model = init_chat_model(
        settings.llm_model,
        timeout=settings.llm_timeout_seconds,
        max_retries=2,
    )
    return create_react_agent(
        model=model,
        tools=[],
        prompt=BUDDY_PROMPT.format(name=settings.buddy_name),
        # Short-term memory only, lost on restart. Qdrant arrives on Day 6
        checkpointer=InMemorySaver(),
    )
