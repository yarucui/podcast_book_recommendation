from datetime import datetime

from podbook.apple_api import lookup_podcast_by_apple_id
from podbook.db import get_session
from podbook.models import Podcast


def get_first_podcast_with_feed():
    with get_session() as session:
        podcast = (
            session.query(Podcast)
            .filter(Podcast.feed_url.isnot(None))
            .first()
        )
        return podcast

        
def get_all_podcasts():
    with get_session() as session:
        podcasts = session.query(Podcast).all()
        return podcasts


def insert_podcast_from_apple_id(apple_id: int, country: str = "US") -> Podcast:
    payload = lookup_podcast_by_apple_id(apple_id=apple_id, country=country)
    if payload is None:
        raise ValueError(f"No podcast found for Apple ID {apple_id}")
    print("payload", payload)

    # Update if exists Insert if not
    with get_session() as session:
        existing = session.query(Podcast).filter_by(apple_id=apple_id).first()

        if existing:
            existing.title = payload.get("collectionName")
            existing.publisher = payload.get("artistName")
            existing.apple_url = payload.get("collectionViewUrl")
            existing.feed_url = payload.get("feedUrl")
            existing.updated_at = datetime.utcnow()
            session.commit()
            session.refresh(existing)
            return existing

        podcast = Podcast(
            apple_id=apple_id,
            title=payload.get("collectionName"),
            publisher=payload.get("artistName"),
            apple_url=payload.get("collectionViewUrl"),
            feed_url=payload.get("feedUrl"),
        )
        session.add(podcast)
        session.commit()
        session.refresh(podcast)
        return podcast
