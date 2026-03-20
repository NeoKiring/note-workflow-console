from pathlib import Path

class FileRepository:
    def write_text(self, path: Path, content: str) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def read_text(self, path: Path) -> str:
        return path.read_text(encoding="utf-8")
