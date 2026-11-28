"""RSS feed fetching and parsing models using feedparser."""

from dataclasses import dataclass

import feedparser


@dataclass
class RSSItem:
    """Represents a single RSS feed article."""

    channel: str
    title: str
    description: str
    link: str


class RSSReader:
    """Fetches and parses RSS/Atom feeds from a given URL."""

    def __init__(self, url: str) -> None:
        self.url = url

    def get_items(self) -> list[RSSItem]:
        feed = feedparser.parse(self.url)
        if getattr(feed, "bozo", False) and not feed.entries:
            raise RuntimeError(f"RSS feed could not be parsed: {feed.bozo_exception}")

        channel_title = feed.feed.get("title", self.url)
        return [
            RSSItem(
                channel=channel_title,
                title=entry.get("title", "(No title)"),
                description=entry.get("description", "(No description)"),
                link=entry.get("link", ""),
            )
            for entry in feed.entries
        ]
