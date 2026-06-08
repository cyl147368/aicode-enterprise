from __future__ import annotations

from pathlib import Path

from aicode.providers.base import ChatMessage, ModelProvider
from aicode.storage.audit import AuditLog
from aicode.storage.sessions import SessionStore
from aicode.tools.commands import CommandTool
from aicode.tools.files import FileTools
from aicode.tools.git import GitTool
from aicode.tools.tests import TestTool


class AgentEngine:
    def __init__(self, project: Path, provider: ModelProvider, sessions: SessionStore, audit: AuditLog) -> None:
        self.project = project.resolve()
        self.provider = provider
        self.sessions = sessions
        self.audit = audit
        self.files = FileTools(self.project)
        self.commands = CommandTool(self.project)
        self.git = GitTool(self.project)
        self.tests = TestTool(self.project)

    def run_once(self, prompt: str) -> str:
        session_id = self.sessions.create_session(project_path=str(self.project), title=prompt[:80] or "新会话")
        self.sessions.add_message(session_id, "user", prompt)
        self.audit.record("session", "user_message", "allow", {"session_id": session_id})
        response = self.provider.complete([ChatMessage(role="user", content=self._build_prompt(prompt))])
        self.sessions.add_message(session_id, "assistant", response.content)
        self.audit.record(
            "model",
            response.provider,
            "allow",
            {"session_id": session_id, "model": response.model},
        )
        return response.content

    def _build_prompt(self, prompt: str) -> str:
        return (
            "你是 AiCode Enterprise，本地 AI 编程助手。"
            "优先给出可执行、简洁、安全的工程建议。\n\n"
            f"用户任务：{prompt}"
        )
