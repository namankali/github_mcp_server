import pytest
from app.services.github_service import GithubService
from app.github.client import GitHubAPIClient
from app.data_access.github_account_repository import GithubAccountRepository
from app.database.client_pg import DatabaseClient
from app.core.config import Settings


@pytest.mark.asyncio
async def test_fetch_repositories_by_user_id() -> None:
    settings = Settings()

    async with GitHubAPIClient(settings) as github_client:
        async with DatabaseClient(settings=settings) as db_client:
            github_service = GithubService(
                github_account_repository=GithubAccountRepository(db_client=db_client),
                encryption_key=settings.github_encryption_key,
                github_client=github_client,
            )

            user_id = 1

            result = await github_service.get_github_repositories(user_id=user_id)

            assert isinstance(result["repositories"], list)
            assert len(result) > 0
