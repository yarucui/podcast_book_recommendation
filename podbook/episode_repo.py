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