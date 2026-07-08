from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.app.core.config import settings



# engine with pooling
engine = create_engine(
    settings.postgres_db,
    pool_size=settings.db_pool_size,
    max_overflow=settings.db_max_overflow,
    echo=False,
    future=True,
    pool_timeout=30,
    pool_recycle=36000,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
        future=True
        )



