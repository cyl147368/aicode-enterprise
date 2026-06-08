from __future__ import annotations

from .base import ChatMessage, ChatResponse


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, model: str = "claude-opus-4-8") -> None:
        self.model = model

    def complete(self, messages: list[ChatMessage]) -> ChatResponse:
        try:
            import anthropic
        except ImportError as exc:
            raise RuntimeError("Anthropic Provider 需要安装: python -m pip install 'aicode-enterprise[anthropic]'") from exc

        client = anthropic.Anthropic()
        response = client.messages.create(
            model=self.model,
            max_tokens=16000,
            thinking={"type": "adaptive"},
            output_config={"effort": "high"},
            messages=[{"role": message.role, "content": message.content} for message in messages],
        )
        text = "".join(block.text for block in response.content if block.type == "text")
        return ChatResponse(content=text, provider=self.name, model=self.model)
