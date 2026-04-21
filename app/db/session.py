from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings


def _build_sqlite_url(sqlite_path: str) -> str:
    """Собирает строку подключения к SQLite."""

    if sqlite_path.startswith("sqlite"):
        return sqlite_path
    return f"sqlite+aiosqlite:///{sqlite_path}"


engine = create_async_engine(_build_sqlite_url(settings.sqlite_path), echo=False)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)
