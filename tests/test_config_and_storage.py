import tempfile
import unittest
from pathlib import Path


class ConfigAndStorageTest(unittest.TestCase):
    def test_app_paths_resolve_user_and_project_locations(self):
        from aicode.config.paths import AppPaths

        with tempfile.TemporaryDirectory() as home, tempfile.TemporaryDirectory() as project:
            paths = AppPaths.create(home=Path(home), project=Path(project))

            self.assertEqual(paths.user_dir, Path(home) / ".aicode")
            self.assertEqual(paths.project_dir, Path(project) / ".aicode")
            self.assertEqual(paths.user_config, Path(home) / ".aicode" / "config.toml")
            self.assertEqual(paths.project_config, Path(project) / ".aicode" / "project.toml")

    def test_settings_load_defaults_and_project_override(self):
        from aicode.config.settings import Settings

        with tempfile.TemporaryDirectory() as home, tempfile.TemporaryDirectory() as project:
            project_dir = Path(project) / ".aicode"
            project_dir.mkdir()
            (project_dir / "project.toml").write_text(
                'provider = "openai-compatible"\npermission = "auto"\nmodel = "local-model"\n',
                encoding="utf-8",
            )

            settings = Settings.load(home=Path(home), project=Path(project))

            self.assertEqual(settings.provider, "openai-compatible")
            self.assertEqual(settings.permission, "auto")
            self.assertEqual(settings.model, "local-model")

    def test_permission_policy_decides_by_mode_and_risk(self):
        from aicode.permissions.policy import PermissionDecision, PermissionPolicy, ToolRisk

        self.assertEqual(PermissionPolicy("safe").decide("read_file", ToolRisk.READ), PermissionDecision.ALLOW)
        self.assertEqual(PermissionPolicy("safe").decide("write_file", ToolRisk.WRITE), PermissionDecision.ASK)
        self.assertEqual(PermissionPolicy("balanced").decide("write_file", ToolRisk.WRITE), PermissionDecision.ALLOW)
        self.assertEqual(PermissionPolicy("balanced").decide("run_command", ToolRisk.EXECUTE), PermissionDecision.ASK)
        self.assertEqual(PermissionPolicy("auto").decide("run_command", ToolRisk.EXECUTE), PermissionDecision.ALLOW)

    def test_audit_log_records_json_lines(self):
        from aicode.storage.audit import AuditLog

        with tempfile.TemporaryDirectory() as tmp:
            log = AuditLog(Path(tmp) / "audit.jsonl")
            log.record(action="tool", name="read_file", decision="allow", detail={"path": "README.md"})
            lines = (Path(tmp) / "audit.jsonl").read_text(encoding="utf-8").splitlines()

            self.assertEqual(len(lines), 1)
            self.assertIn('"action": "tool"', lines[0])
            self.assertIn('"name": "read_file"', lines[0])

    def test_session_store_persists_messages(self):
        from aicode.storage.sessions import SessionStore

        with tempfile.TemporaryDirectory() as tmp:
            store = SessionStore(Path(tmp) / "sessions.sqlite3")
            session_id = store.create_session(project_path="/work", title="测试")
            store.add_message(session_id, role="user", content="你好")
            messages = store.list_messages(session_id)

            self.assertEqual(messages, [{"role": "user", "content": "你好"}])
