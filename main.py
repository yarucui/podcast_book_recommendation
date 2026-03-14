from podbook.db import create_tables, test_connection
from podbook.podcast_repo import get_first_podcast_with_feed
from podbook.rss import parse_feed

print(test_connection())
create_tables()

podcast = get_first_podcast_with_feed()

if podcast is None:
    print("No podcast with feed_url found in database.")
else:
    print(f"\nPodcast: {podcast.title}")
    print(f"Feed URL: {podcast.feed_url}\n")

    feed = parse_feed(podcast.feed_url)

    print("First 5 episodes from RSS:\n")

    for entry in feed.entries[:5]:
        print("-", entry.get("title", "(no title)"))