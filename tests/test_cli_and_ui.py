import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


class CliAndUiTest(unittest.TestCase):
    def test_cli_doctor_prints_ok(self):
        from aicode.cli import main

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = main(["doctor"])

        self.assertEqual(code, 0)
        self.assertIn("AiCode 环境正常", buffer.getvalue())

    def test_cli_init_creates_project_files(self):
        from aicode.cli import main

        with tempfile.TemporaryDirectory() as tmp:
            code = main(["init", "--project", tmp])

            self.assertEqual(code, 0)
            self.assertTrue((Path(tmp) / ".aicode" / "project.toml").exists())
            self.assertTrue((Path(tmp) / ".aicode" / "permissions.toml").exists())

    def test_cli_run_mock_records_response(self):
        from aicode.cli import main

        with tempfile.TemporaryDirectory() as tmp:
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = main(["run", "总结项目", "--project", tmp, "--mock"])

            self.assertEqual(code, 0)
            self.assertIn("MockProvider", buffer.getvalue())
            self.assertTrue((Path(tmp) / ".aicode" / "sessions.sqlite3").exists())

    def test_web_app_renders_dashboard_html(self):
        from aicode.ui.web import render_dashboard

        html = render_dashboard(project=Path.cwd(), sessions=[], audit_lines=[])

        self.assertIn("AiCode Enterprise", html)
        self.assertIn("会话", html)
        self.assertIn("审计", html)

    def test_tui_banner_contains_product_name(self):
        from aicode.ui.tui import banner

        self.assertIn("AiCode", banner())
