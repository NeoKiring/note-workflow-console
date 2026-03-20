class MarkdownArtifactParser:
    """MVP 用の簡易 parser。
    将来的には artifact type ごとの parser へ分割する。
    """

    def parse(self, markdown: str) -> dict[str, list[str]]:
        sections: dict[str, list[str]] = {}
        current = "body"
        sections[current] = []
        for line in markdown.splitlines():
            if line.startswith("#"):
                current = line.lstrip("#").strip() or "unnamed"
                sections.setdefault(current, [])
                continue
            sections[current].append(line)
        return sections
