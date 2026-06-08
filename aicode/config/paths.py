from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppPaths:
    home: Path
    project: Path
    user_dir: Path
    project_dir: Path
    user_config: Path
    project_config: Path
    user_sessions: Path
    project_sessions: Path
    user_audit: Path
    project_audit: Path

    @classmethod
    def create(cls, home: Path | None = None, project: Path | None = None) -> "AppPaths":
        home_path = (home or Path.home()).expanduser().resolve()
        project_path = (project or Path.cwd()).resolve()
        user_dir = home_path / ".aicode"
        project_dir = project_path / ".aicode"
        return cls(
            home=home_path,
            project=project_path,
            user_dir=user_dir,
            project_dir=project_dir,
            user_config=user_dir / "config.toml",
            project_config=project_dir / "project.toml",
            user_sessions=user_dir / "sessions.sqlite3",
            project_sessions=project_dir / "sessions.sqlite3",
            user_audit=user_dir / "audit.jsonl",
            project_audit=project_dir / "audit.jsonl",
        )

    def ensure(self) -> None:
        self.user_dir.mkdir(parents=True, exist_ok=True)
        self.project_dir.mkdir(parents=True, exist_ok=True)
