from podbook.db import create_tables, test_connection
from podbook.episode_repo import get_one_episode_missing_transcript

print(test_connection())
create_tables()

episode = get_one_episode_missing_transcript()

if episode is None:
    print("No episode needs a transcript.")
else:
    print("Episode needing transcript:\n")
    print(f"id={episode.id}")
    print(f"podcast_id={episode.podcast_id}")
    print(f"title={episode.title}")
    print(f"audio_url={episode.audio_url}")
    print(f"transcript_status={episode.transcript_status}")