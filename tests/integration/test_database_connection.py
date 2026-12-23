import pytest
from app.database.client_pg import DatabaseClient
from app.core.config import Settings


@pytest.mark.asyncio
async def test_neondb_connectivity() -> None:
    settings = Settings()

    async with DatabaseClient(settings=settings) as db_client:
        result = await db_client.fetch(query="select current_user;")

        assert result[0]["current_user"] == "github-mcp-read"
