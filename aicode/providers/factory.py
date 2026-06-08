from __future__ import annotations

from .base import ModelProvider
from .mock import MockProvider


def create_provider(name: str, model: str | None = None, **kwargs: object) -> ModelProvider:
    if name == "mock":
        return MockProvider(model=model or "mock-model")
    if name == "anthropic":
        from .anthropic_provider import AnthropicProvider

        return AnthropicProvider(model=model or "claude-opus-4-8")
    if name in {"openai-compatible", "openai"}:
        from .openai_compatible import OpenAICompatibleProvider

        return OpenAICompatibleProvider(
            model=model or str(kwargs.get("default_model", "gpt-4.1")),
            base_url=str(kwargs.get("base_url", "https://api.openai.com/v1")),
        )
    raise ValueError(f"未知 Provider: {name}")
