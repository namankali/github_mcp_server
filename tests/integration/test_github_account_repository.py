import pytest
from app.data_access.github_account_repository import GithubAccountRepository
from app.database.client_pg import DatabaseClient
from app.core.config import Settings


@pytest.mark.asyncio
async def test_fetch_details_when_user_is_present() -> None:
    settings = Settings()

    async with DatabaseClient(settings=settings) as db_client:
        github_repo_instance = GithubAccountRepository(db_client=db_client)

        result = await github_repo_instance.fetch_encrypted_pat(user_id=1)

        assert result is not None


@pytest.mark.asyncio
async def test_when_no_user_is_present() -> None:
    settings = Settings()

    async with DatabaseClient(settings=settings) as db_client:
        github_repo_instance = GithubAccountRepository(db_client=db_client)

        result = await github_repo_instance.fetch_encrypted_pat(user_id=10)

        assert result is None
