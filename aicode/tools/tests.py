from __future__ import annotations

from pathlib import Path

from .commands import CommandResult, CommandTool


class TestTool:
    def __init__(self, root: Path) -> None:
        self.command = CommandTool(root)

    def run_tests(self, command: str = "python -m unittest discover -s tests") -> CommandResult:
        return self.command.run(command)
