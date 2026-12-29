"""Articles are Markdown files in content/insights/. Files starting with "_" are drafts."""
from pathlib import Path

import markdown

FOLDER = Path(__file__).parent / "content" / "insights"


def load(folder: Path = FOLDER) -> list[dict]:
    articles = []
    for path in folder.glob("*.md"):
        if path.name.startswith("_"):
            continue
        md = markdown.Markdown(extensions=["meta"])
        body = md.convert(path.read_text(encoding="utf-8"))
        meta = {key: " ".join(value) for key, value in md.Meta.items()}
        articles.append({
            "slug": path.stem,
            "title": meta.get("title", path.stem),
            "date": meta.get("date", ""),
            "summary": meta.get("summary", ""),
            "body": body,
        })
    return sorted(articles, key=lambda a: a["date"], reverse=True)
