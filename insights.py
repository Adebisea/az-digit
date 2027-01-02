"""Articles are Markdown files in content/insights/. Files starting with "_" are drafts."""
from datetime import date
from pathlib import Path

import markdown

FOLDER = Path(__file__).parent / "content" / "insights"


def readable(value: str) -> str:
    """"2027-01-02" becomes "2 January 2027". Anything else is shown as written."""
    try:
        day = date.fromisoformat(value)
    except ValueError:
        return value
    return f"{day.day} {day:%B %Y}"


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
            "shown_date": readable(meta.get("date", "")),
            "summary": meta.get("summary", ""),
            "body": body,
            # The opening paragraph, shown on the Insights page.
            "excerpt": body[:body.find("</p>") + 4] if "</p>" in body else "",
        })
    return sorted(articles, key=lambda a: a["date"], reverse=True)
