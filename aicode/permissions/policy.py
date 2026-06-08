from __future__ import annotations

from enum import Enum


class ToolRisk(str, Enum):
    READ = "read"
    WRITE = "write"
    EXECUTE = "execute"


class PermissionDecision(str, Enum):
    ALLOW = "allow"
    ASK = "ask"
    DENY = "deny"


class PermissionPolicy:
    def __init__(self, mode: str) -> None:
        if mode not in {"safe", "balanced", "auto"}:
            raise ValueError(f"未知权限模式: {mode}")
        self.mode = mode

    def decide(self, tool_name: str, risk: ToolRisk) -> PermissionDecision:
        if self.mode == "auto":
            return PermissionDecision.ALLOW
        if risk == ToolRisk.READ:
            return PermissionDecision.ALLOW
        if self.mode == "balanced" and risk == ToolRisk.WRITE:
            return PermissionDecision.ALLOW
        return PermissionDecision.ASK
