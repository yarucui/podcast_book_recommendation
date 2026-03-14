from datetime import datetime

from podbook.db import get_session
from podbook.models import Episode

def save_episode(
    podcast_id: int,
    guid: str,
    title: str | None,
    published_at: datetime | None,
    audio_url: str | None,
    link_url: str | None,
) -> Episode:
    with get_session() as session:
        existing = (
            session.query(Episode)
            .filter_by(podcast_id=podcast_id, guid=guid)
            .first()
        )

        if existing:
            existing.title = title
            existing.published_at = published_at
            existing.audio_url = audio_url
            existing.link_url = link_url
            existing.updated_at = datetime.utcnow()
            session.commit()
            session.refresh(existing)
            return existing

        episode = Episode(
            podcast_id=podcast_id,
            guid=guid,
            title=title,
            published_at=published_at,
            audio_url=audio_url,
            link_url=link_url,
        )
        session.add(episode)
        session.commit()
        session.refresh(episode)
        return episode


def get_episodes_for_podcast(podcast_id: int):
    with get_session() as session:
        episodes = (
            session.query(Episode)
            .filter_by(podcast_id=podcast_id)
            .order_by(Episode.published_at.desc())
            .all()
        )
        return episodes


def get_one_episode_missing_transcript():
    with get_session() as session:
        episode = (
            session.query(Episode)
            .filter_by(transcript_status="missing")
            .order_by(Episode.published_at.desc())
            .first()
        )
        return episode


def save_transcript_for_episode(episode_id: int, transcript_text: str):
    with get_session() as session:
        episode = session.query(Episode).filter_by(id=episode_id).first()

        if episode is None:
            raise ValueError(f"Episode {episode_id} not found")

        episode.transcript_text = transcript_text
        episode.transcript_status = "fetched"
        episode.updated_at = datetime.utcnow()

        session.commit()
        session.refresh(episode)
        return episode


def fetch_and_save_transcript_for_episode(episode_id: int, provider):
    with get_session() as session:
        episode = session.query(Episode).filter_by(id=episode_id).first()

        if episode is None:
            raise ValueError(f"Episode {episode_id} not found")

        if not episode.audio_url:
            raise ValueError(f"Episode {episode_id} has no audio_url")

        transcript_text = provider.get_transcript(episode.audio_url)

        if not transcript_text:
            episode.transcript_status = "failed"
            session.commit()
            session.refresh(episode)
            return episode

        episode.transcript_text = transcript_text
        episode.transcript_status = "fetched"
        episode.updated_at = datetime.utcnow()

        session.commit()
        session.refresh(episode)
        return episode