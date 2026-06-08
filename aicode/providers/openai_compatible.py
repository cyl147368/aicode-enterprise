from __future__ import annotations

from .base import ChatMessage, ChatResponse


class OpenAICompatibleProvider:
    name = "openai-compatible"

    def __init__(self, model: str, base_url: str = "https://api.openai.com/v1") -> None:
        self.model = model
        self.base_url = base_url

    def complete(self, messages: list[ChatMessage]) -> ChatResponse:
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("OpenAI-compatible Provider 需要安装: python -m pip install 'aicode-enterprise[openai]'") from exc

        client = OpenAI(base_url=self.base_url)
        response = client.chat.completions.create(
            model=self.model,
            messages=[{"role": message.role, "content": message.content} for message in messages],
        )
        content = response.choices[0].message.content or ""
        return ChatResponse(content=content, provider=self.name, model=self.model)
