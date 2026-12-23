import asyncpg
from app.core.config import Settings


class DatabaseClient:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.pool: asyncpg.Pool | None = None

    async def __aenter__(self):
        self.pool = await asyncpg.create_pool(
            dsn=self.settings.pg_url,
            min_size=self.settings.pg_min_pool_size,
            max_size=self.settings.pg_max_pool_size,
            command_timeout=self.settings.pg_command_timeout,
        )

        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.pool is not None:
            await self.pool.close()
            self.pool = None

    async def fetch(self, query, *args) -> list[asyncpg.Record]:
        if self.pool is None:
            raise RuntimeError("Postgresql pool has not been initialised")

        return await self.pool.fetch(query, *args)

    async def fetch_row(self, query, *args) -> asyncpg.Record:
        if self.pool is None:
            raise RuntimeError("Postgresql pool has not been initialised")

        return await self.pool.fetchrow(query, *args)
