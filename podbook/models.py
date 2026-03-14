from datetime import datetime

from sqlalchemy import BigInteger, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import UniqueConstraint

class Base(DeclarativeBase):
    pass


class Podcast(Base):
    __tablename__ = "podcast"

    id: Mapped[int] = mapped_column(primary_key=True)
    apple_id: Mapped[int | None] = mapped_column(BigInteger, unique=True)
    title: Mapped[str | None] = mapped_column(String)
    publisher: Mapped[str | None] = mapped_column(String)
    apple_url: Mapped[str | None] = mapped_column(String)
    feed_url: Mapped[str | None] = mapped_column(String, unique=True)
    last_seeded_rank: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Episode(Base):
    __tablename__ = "episode"

    __table_args__ = (
        UniqueConstraint("podcast_id", "guid", name="uq_episode_podcast_guid"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    podcast_id: Mapped[int] = mapped_column(ForeignKey("podcast.id"), nullable=False)

    guid: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str | None] = mapped_column(String)
    published_at: Mapped[datetime | None] = mapped_column(DateTime)

    audio_url: Mapped[str | None] = mapped_column(String)
    link_url: Mapped[str | None] = mapped_column(String)

    transcript_status: Mapped[str] = mapped_column(String, default="missing")
    extract_status: Mapped[str] = mapped_column(String, default="pending")

    transcript_text: Mapped[str | None] = mapped_column(Text)
    transcript_hash: Mapped[str | None] = mapped_column(String)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)