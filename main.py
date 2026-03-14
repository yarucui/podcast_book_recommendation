from podbook.db import create_tables, test_connection
from podbook.episode_repo import save_episode
from podbook.podcast_repo import get_first_podcast_with_feed
from podbook.rss import (
    get_entry_audio_url,
    get_entry_guid,
    parse_entry_published_at,
    parse_feed,
)

print(test_connection())
create_tables()

podcast = get_first_podcast_with_feed()

if podcast is None:
    print("No podcast with feed_url found in database.")
else:
    print(f"Podcast: {podcast.title}")
    print(f"Feed URL: {podcast.feed_url}\n")

    feed = parse_feed(podcast.feed_url)

    count = 0

    for entry in feed.entries[:10]:
        guid = get_entry_guid(entry)
        if not guid:
            continue

        episode = save_episode(
            podcast_id=podcast.id,
            guid=guid,
            title=entry.get("title"),
            published_at=parse_entry_published_at(entry),
            audio_url=get_entry_audio_url(entry),
            link_url=entry.get("link"),
        )

        count += 1
        print(f"Saved episode: {episode.title}")

    print(f"\nDone. Saved or updated {count} episodes.")