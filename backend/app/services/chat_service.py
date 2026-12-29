class ChatService:
    """Sits between the API and the agent, so routes know nothing about LangChain."""

    def __init__(self, agent):
        self._agent = agent

    async def reply(
        self, session_id: str, message: str, nickname: str | None = None
    ) -> str:
        result = await self._agent.ainvoke(
            {"messages": [{"role": "user", "content": message}]},
            config={"configurable": {"thread_id": session_id}},
            context={"nickname": nickname},
        )
        text = str(result["messages"][-1].text).strip()
        if not text:
            raise RuntimeError("The model returned an empty reply")
        return text
