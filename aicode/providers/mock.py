from __future__ import annotations

from .base import ChatMessage, ChatResponse


class MockProvider:
    name = "mock"

    def __init__(self, model: str = "mock-model") -> None:
        self.model = model

    def complete(self, messages: list[ChatMessage]) -> ChatResponse:
        last = messages[-1].content if messages else ""
        return ChatResponse(
            content=f"MockProvider 已收到: {last}",
            provider=self.name,
            model=self.model,
        )
