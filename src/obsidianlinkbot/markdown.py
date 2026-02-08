import re
import logging
from datetime import date
from pathlib import Path
from obsidianlinkbot.parser import Article

logger = logging.getLogger(__name__)


def generate_markdown(article: Article, path: Path):
    logger.info(f"Saving to markdown in {path}")
    title = _format_title(article.title)

    if not path.exists():
        raise ValueError(f"Path {path} does not exist")

    file = path / f"{title}.md"

    counter = 1
    while file.exists():
        file = path / f"{title}-{counter}.md"
        counter += 1

    logger.info(f"Creating {file} file")

    with open(file, "w") as fd:
        fd.write(f"---\n")
        fd.write(f"source: {article.url}\n")
        fd.write(f"date: {date.today().isoformat()}\n")
        fd.write(f"---\n\n")
        fd.write(f"# {article.title}\n\n")
        fd.write(article.body)


def _format_title(title: str) -> str:
    safe_title = re.sub(r'[^a-zA-Z0-9 ]', '', title)
    safe_title = re.sub(r' +', '-', safe_title).strip('-')[:100]
    return safe_title
