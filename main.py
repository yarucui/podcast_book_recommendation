from podbook.db import create_tables, test_connection
from podbook.podcast_repo import insert_podcast_from_apple_id

print(test_connection())
create_tables()

# Example Apple podcast ID
podcast = insert_podcast_from_apple_id(apple_id=1089022756, country="US")

print("Inserted podcast:")
print(f"id={podcast.id}")
print(f"apple_id={podcast.apple_id}")
print(f"title={podcast.title}")
print(f"publisher={podcast.publisher}")
print(f"feed_url={podcast.feed_url}")
