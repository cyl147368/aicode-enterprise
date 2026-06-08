from __future__ import annotations

from pathlib import Path

from .commands import CommandTool


class GitTool:
    def __init__(self, root: Path) -> None:
        self.command = CommandTool(root)

    def status(self) -> str:
        result = self.command.run("git status --short --branch")
        return result.stdout if result.exit_code == 0 else result.stderr

    def diff(self) -> str:
        result = self.command.run("git diff -- .")
        return result.stdout if result.exit_code == 0 else result.stderr
