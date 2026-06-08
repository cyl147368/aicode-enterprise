from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CommandResult:
    exit_code: int
    stdout: str
    stderr: str


class CommandTool:
    def __init__(self, root: Path, timeout_seconds: int = 120) -> None:
        self.root = root.resolve()
        self.timeout_seconds = timeout_seconds

    def run(self, command: str) -> CommandResult:
        completed = subprocess.run(
            command,
            cwd=self.root,
            shell=True,
            text=True,
            capture_output=True,
            timeout=self.timeout_seconds,
        )
        return CommandResult(completed.returncode, completed.stdout, completed.stderr)
