from __future__ import annotations

import threading
from pathlib import Path

from .web import serve_web


def launch_desktop(project: Path, host: str = "127.0.0.1", port: int = 8765) -> None:
    url = f"http://{host}:{port}"
    thread = threading.Thread(target=serve_web, args=(project, host, port), daemon=True)
    thread.start()
    try:
        import webview
    except ImportError:
        print(f"未安装 pywebview，已启动 Web 界面：{url}")
        print("如需桌面壳，请安装：python -m pip install 'aicode-enterprise[desktop]'")
        thread.join()
        return
    webview.create_window("AiCode Enterprise", url)
    webview.start()
