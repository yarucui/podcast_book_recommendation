import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

load_dotenv()


def get_engine():
    url = os.environ["DATABASE_URL"]
    return create_engine(url, pool_pre_ping=True)


def test_connection() -> str:
    engine = get_engine()
    with engine.connect() as conn:
        value = conn.execute(text("SELECT 1")).scalar_one()
    return f"DB OK, SELECT 1 -> {value}"


def get_session() -> Session:
    engine = get_engine()
    return Session(engine)


def create_tables() -> None:
    from podbook.models import Base
    engine = get_engine()
    Base.metadata.create_all(engine)
