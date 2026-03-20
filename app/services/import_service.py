from pathlib import Path

from app.parsers.markdown_parser import MarkdownArtifactParser

class ImportService:
    def __init__(self, content_root: str = "content/projects") -> None:
        self.content_root = Path(content_root)
        self.parser = MarkdownArtifactParser()

    def save_raw_output(self, project_id: str, case_id: str, filename: str, content: str) -> Path:
        raw_dir = self.content_root / project_id / case_id / "raw"
        raw_dir.mkdir(parents=True, exist_ok=True)
        path = raw_dir / filename
        path.write_text(content, encoding="utf-8")
        return path

    def parse_markdown(self, markdown: str) -> dict[str, list[str]]:
        return self.parser.parse(markdown)
