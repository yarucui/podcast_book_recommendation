from podbook.db import create_tables, test_connection
from podbook.episode_repo import (
    fetch_and_save_transcript_for_episode,
    get_one_episode_missing_transcript,
)
from podbook.providers.dummy_transcript_provider import DummyTranscriptProvider

print(test_connection())
create_tables()

episode = get_one_episode_missing_transcript()

if episode is None:
    print("No episode needs a transcript.")
else:
    print("Before transcript fetch:\n")
    print(f"id={episode.id}")
    print(f"title={episode.title}")
    print(f"audio_url={episode.audio_url}")
    print(f"transcript_status={episode.transcript_status}")
    print()

    provider = DummyTranscriptProvider()
    updated_episode = fetch_and_save_transcript_for_episode(episode.id, provider)

    print("After transcript fetch:\n")
    print(f"id={updated_episode.id}")
    print(f"title={updated_episode.title}")
    print(f"transcript_status={updated_episode.transcript_status}")
    print(f"transcript_text={updated_episode.transcript_text}")