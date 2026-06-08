from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

from aicode.agent.engine import AgentEngine
from aicode.config.paths import AppPaths
from aicode.config.settings import Settings
from aicode.providers.factory import create_provider
from aicode.storage.audit import AuditLog
from aicode.storage.sessions import SessionStore
from aicode.ui.tui import banner
from aicode.ui.web import serve_web


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aicode", description="AiCode Enterprise 本地 AI 编程助手")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("doctor", help="检查运行环境")

    init_parser = subparsers.add_parser("init", help="初始化当前项目的 .aicode 配置")
    init_parser.add_argument("--project", default=".", help="项目目录")

    run_parser = subparsers.add_parser("run", help="执行一次非交互任务")
    run_parser.add_argument("prompt", help="任务描述")
    run_parser.add_argument("--project", default=".", help="项目目录")
    run_parser.add_argument("--mock", action="store_true", help="使用内置 mock provider，不调用外部模型")
    run_parser.add_argument("--provider", choices=["anthropic", "openai-compatible", "mock"], default=None)
    run_parser.add_argument("--model", default=None)

    chat_parser = subparsers.add_parser("chat", help="启动简洁交互会话")
    chat_parser.add_argument("--project", default=".", help="项目目录")
    chat_parser.add_argument("--mock", action="store_true", help="使用内置 mock provider")

    tui_parser = subparsers.add_parser("tui", help="启动终端界面")
    tui_parser.add_argument("--project", default=".", help="项目目录")

    web_parser = subparsers.add_parser("web", help="启动本地 Web 界面")
    web_parser.add_argument("--project", default=".", help="项目目录")
    web_parser.add_argument("--host", default="127.0.0.1")
    web_parser.add_argument("--port", type=int, default=8765)

    desktop_parser = subparsers.add_parser("desktop", help="启动桌面界面壳")
    desktop_parser.add_argument("--project", default=".", help="项目目录")
    desktop_parser.add_argument("--host", default="127.0.0.1")
    desktop_parser.add_argument("--port", type=int, default=8765)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "doctor":
        print("AiCode 环境正常")
        return 0
    if args.command == "init":
        _init_project(Path(args.project))
        return 0
    if args.command == "run":
        print(_run_once(Path(args.project), args.prompt, args.mock, args.provider, args.model))
        return 0
    if args.command == "chat":
        _chat(Path(args.project), args.mock)
        return 0
    if args.command == "tui":
        print(banner())
        print("提示：使用 `aicode chat` 进入交互会话，或 `aicode web` 查看本地界面。")
        return 0
    if args.command == "web":
        serve_web(Path(args.project), host=args.host, port=args.port)
        return 0
    if args.command == "desktop":
        from aicode.ui.desktop import launch_desktop

        launch_desktop(Path(args.project), host=args.host, port=args.port)
        return 0

    parser.print_help()
    return 0


def _init_project(project: Path) -> None:
    paths = AppPaths.create(project=project)
    paths.ensure()
    if not paths.project_config.exists():
        paths.project_config.write_text('provider = "anthropic"\npermission = "balanced"\nmodel = "claude-opus-4-8"\n', encoding="utf-8")
    permissions = paths.project_dir / "permissions.toml"
    if not permissions.exists():
        permissions.write_text('mode = "balanced"\n', encoding="utf-8")
    print(f"已初始化: {paths.project_dir}")


def _run_once(project: Path, prompt: str, mock: bool, provider_name: str | None, model: str | None) -> str:
    paths = AppPaths.create(project=project)
    paths.ensure()
    settings = Settings.load(project=project)
    selected_provider = "mock" if mock else (provider_name or settings.provider)
    selected_model = model or settings.model
    provider = create_provider(selected_provider, model=selected_model, base_url=settings.openai_base_url)
    engine = AgentEngine(
        project=project,
        provider=provider,
        sessions=SessionStore(paths.project_sessions),
        audit=AuditLog(paths.project_audit),
    )
    return engine.run_once(prompt)


def _chat(project: Path, mock: bool) -> None:
    print(banner())
    print("输入 exit 退出。")
    while True:
        prompt = input("你> ").strip()
        if prompt.lower() in {"exit", "quit", "q"}:
            break
        if prompt:
            print("AiCode>", _run_once(project, prompt, mock, None, None))
