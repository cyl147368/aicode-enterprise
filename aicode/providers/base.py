from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ChatMessage:
    role: str
    content: str


@dataclass(frozen=True)
class ChatResponse:
    content: str
    provider: str
    model: str


class ModelProvider(Protocol):
    name: str
    model: str

    def complete(self, messages: list[ChatMessage]) -> ChatResponse:
        """返回一次完整模型响应。"""
