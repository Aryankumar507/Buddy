from langchain.agents import create_agent
from langchain.agents.middleware import ModelRequest, dynamic_prompt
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

    @dynamic_prompt
    def buddy_prompt(request: ModelRequest) -> str:
        context = request.runtime.context or {}
        return BUDDY_PROMPT.format(name=context.get("nickname") or settings.buddy_name)

    return create_agent(
        model=model,
        tools=[],
        middleware=[buddy_prompt],
        # Short-term memory only, lost on restart. Qdrant arrives on Day 6
        checkpointer=InMemorySaver(),
    )
