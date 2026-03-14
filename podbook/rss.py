from datetime import datetime
from email.utils import parsedate_to_datetime

import feedparser


def parse_feed(feed_url: str):
    return feedparser.parse(feed_url)


def parse_entry_published_at(entry) -> datetime | None:
    published_raw = entry.get("published") or entry.get("updated")
    if not published_raw:
        return None

    try:
        return parsedate_to_datetime(published_raw)
    except Exception:
        return None


def get_entry_audio_url(entry) -> str | None:
    enclosures = entry.get("enclosures") or []
    if enclosures:
        return enclosures[0].get("href")
    return None


def get_entry_guid(entry) -> str | None:
    return (
        entry.get("id")
        or entry.get("guid")
        or entry.get("link")
    )