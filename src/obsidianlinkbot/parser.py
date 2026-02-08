import trafilatura
from dataclasses import dataclass


@dataclass
class Article:
    title: str
    body: str
    url: str


def parse(url: str) -> Article:
    resp = trafilatura.fetch_url(url)

    if not resp:
        raise ValueError("Failed to fetch url")

    metadata = trafilatura.extract_metadata(resp)

    title = metadata.title if metadata and metadata.title else "Untitled"

    body = trafilatura.extract(resp,
        include_comments=False,
        include_images=False,
        include_tables=False,
        output_format="markdown"
    )

    if not body:
        raise ValueError("Failed to extract content")

    return Article(title, body, url)
