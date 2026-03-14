import feedparser


def parse_feed(feed_url: str):
    feed = feedparser.parse(feed_url)
    return feed