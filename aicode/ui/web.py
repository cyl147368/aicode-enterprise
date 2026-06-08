from __future__ import annotations

from html import escape
from pathlib import Path

from aicode.config.paths import AppPaths
from aicode.storage.sessions import SessionStore


def render_dashboard(project: Path, sessions: list[dict[str, str]], audit_lines: list[str]) -> str:
    session_items = "".join(f"<li><code>{escape(item.get('id', ''))}</code> {escape(item.get('title', ''))}</li>" for item in sessions)
    audit_items = "".join(f"<li><pre>{escape(line)}</pre></li>" for line in audit_lines[-100:])
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <title>AiCode Enterprise</title>
  <style>
    body {{ font-family: system-ui, sans-serif; margin: 2rem; background: #f7f7f8; color: #1f2937; }}
    .card {{ background: white; border: 1px solid #e5e7eb; border-radius: 12px; padding: 1rem; margin: 1rem 0; }}
    code, pre {{ background: #f3f4f6; padding: .2rem .4rem; border-radius: 6px; }}
  </style>
</head>
<body>
  <h1>AiCode Enterprise</h1>
  <p>项目：<code>{escape(str(project))}</code></p>
  <section class="card"><h2>会话</h2><ul>{session_items or '<li>暂无会话</li>'}</ul></section>
  <section class="card"><h2>审计</h2><ul>{audit_items or '<li>暂无审计记录</li>'}</ul></section>
</body>
</html>"""


def serve_web(project: Path, host: str = "127.0.0.1", port: int = 8765) -> None:
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    project = project.resolve()
    paths = AppPaths.create(project=project)
    paths.ensure()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            sessions = SessionStore(paths.project_sessions).list_sessions() if paths.project_sessions.exists() else []
            audit_lines = paths.project_audit.read_text(encoding="utf-8").splitlines() if paths.project_audit.exists() else []
            body = render_dashboard(project, sessions, audit_lines).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            return

    server = ThreadingHTTPServer((host, port), Handler)
    print(f"AiCode Web 已启动: http://{host}:{port}")
    server.serve_forever()
