from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, BigInteger, Integer, DateTime
from datetime import datetime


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