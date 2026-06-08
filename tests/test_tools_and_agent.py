import tempfile
import unittest
from pathlib import Path


class ToolsAndAgentTest(unittest.TestCase):
    def test_file_tools_read_write_edit_and_search_inside_workspace(self):
        from aicode.tools.files import FileTools

        with tempfile.TemporaryDirectory() as tmp:
            tools = FileTools(Path(tmp))
            tools.write_file("src/app.py", "print('hello')\n")
            self.assertEqual(tools.read_file("src/app.py"), "print('hello')\n")
            tools.edit_file("src/app.py", "hello", "world")
            self.assertEqual(tools.search_text("world"), ["src/app.py"])

    def test_file_tools_reject_path_escape(self):
        from aicode.tools.files import FileTools

        with tempfile.TemporaryDirectory() as tmp:
            tools = FileTools(Path(tmp))
            with self.assertRaises(ValueError):
                tools.read_file("../secret.txt")

    def test_command_tool_runs_allowed_command_in_workspace(self):
        from aicode.tools.commands import CommandTool

        with tempfile.TemporaryDirectory() as tmp:
            result = CommandTool(Path(tmp)).run("python -c \"print('ok')\"")

            self.assertEqual(result.exit_code, 0)
            self.assertEqual(result.stdout.strip(), "ok")

    def test_git_tool_reports_not_repository(self):
        from aicode.tools.git import GitTool

        with tempfile.TemporaryDirectory() as tmp:
            status = GitTool(Path(tmp)).status()

            self.assertIn("not a git repository", status.lower())

    def test_agent_records_session_and_uses_mock_provider(self):
        from aicode.agent.engine import AgentEngine
        from aicode.providers.mock import MockProvider
        from aicode.storage.audit import AuditLog
        from aicode.storage.sessions import SessionStore

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            engine = AgentEngine(
                project=root,
                provider=MockProvider(),
                sessions=SessionStore(root / ".aicode" / "sessions.sqlite3"),
                audit=AuditLog(root / ".aicode" / "audit.jsonl"),
            )
            response = engine.run_once("你好")

            self.assertIn("MockProvider", response)
            self.assertTrue((root / ".aicode" / "audit.jsonl").exists())
