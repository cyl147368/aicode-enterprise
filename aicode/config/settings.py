from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .paths import AppPaths


@dataclass(frozen=True)
class Settings:
    provider: str = "anthropic"
    model: str = "claude-opus-4-8"
    permission: str = "balanced"
    openai_base_url: str = "https://api.openai.com/v1"

    @classmethod
    def load(cls, home: Path | None = None, project: Path | None = None) -> "Settings":
        paths = AppPaths.create(home=home, project=project)
        data: dict[str, Any] = {}
        data.update(_read_toml(paths.user_config))
        data.update(_read_toml(paths.project_config))
        allowed = {field for field in cls.__dataclass_fields__}
        filtered = {key: value for key, value in data.items() if key in allowed}
        return cls(**filtered)


def _read_toml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("rb") as file:
        return tomllib.load(file)
