import unittest
from pathlib import Path


class ProjectStructureTest(unittest.TestCase):
    def test_project_has_expected_files(self):
        root = Path(__file__).resolve().parents[1]

        self.assertTrue((root / "pyproject.toml").exists())
        self.assertTrue((root / "README.md").exists())
        self.assertTrue((root / "aicode" / "__init__.py").exists())
        self.assertTrue((root / "aicode" / "__main__.py").exists())

    def test_package_exports_version(self):
        import aicode

        self.assertIsInstance(aicode.__version__, str)
        self.assertTrue(aicode.__version__)
