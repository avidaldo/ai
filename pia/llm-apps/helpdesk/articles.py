"""The shop's help centre: one Markdown file per article, in helpdesk/articles/."""

from pathlib import Path

import pandas as pd

ARTICLES_DIR = Path(__file__).resolve().parent / "articles"


def load_articles() -> pd.DataFrame:
    """One row per article: its id (the file name), its title (the first line) and its text."""
    rows = []
    for path in sorted(ARTICLES_DIR.glob("*.md")):
        title_line, body = path.read_text(encoding="utf-8").split("\n", 1)
        rows.append({"id": path.stem, "title": title_line.removeprefix("# ").strip(), "text": body.strip()})
    return pd.DataFrame(rows)
