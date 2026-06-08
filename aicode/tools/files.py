from __future__ import annotations

from pathlib import Path


class FileTools:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()

    def read_file(self, path: str) -> str:
        return self._resolve(path).read_text(encoding="utf-8")

    def write_file(self, path: str, content: str) -> None:
        target = self._resolve(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def edit_file(self, path: str, old: str, new: str) -> None:
        target = self._resolve(path)
        content = target.read_text(encoding="utf-8")
        if old not in content:
            raise ValueError("要替换的内容不存在")
        target.write_text(content.replace(old, new, 1), encoding="utf-8")

    def glob_files(self, pattern: str) -> list[str]:
        return sorted(
            self._relative(path)
            for path in self.root.glob(pattern)
            if path.is_file() and ".aicode" not in path.parts
        )

    def search_text(self, text: str) -> list[str]:
        matches: list[str] = []
        for path in self.root.rglob("*"):
            if not path.is_file() or ".aicode" in path.parts:
                continue
            try:
                if text in path.read_text(encoding="utf-8"):
                    matches.append(self._relative(path))
            except UnicodeDecodeError:
                continue
        return sorted(matches)

    def _resolve(self, path: str) -> Path:
        target = (self.root / path).resolve()
        if target != self.root and self.root not in target.parents:
            raise ValueError("路径越界，拒绝访问工作区外文件")
        return target

    def _relative(self, path: Path) -> str:
        return path.resolve().relative_to(self.root).as_posix()
