import asyncpg
from app.database.client_pg import DatabaseClient


class GithubAccountRepository:

    def __init__(self, db_client: DatabaseClient):
        self.db_client = db_client

    async def fetch_encrypted_pat(self, user_id: int) -> asyncpg.Record | None:
        query = """
            SELECT access_token, iv, tag
            FROM github_accounts
            WHERE user_id = $1
        """
        result = await self.db_client.fetch_row(query, user_id)

        return result

    async def is_user_authorised_to_access_repo(
        self, user_id: int, repo_id: int
    ) -> asyncpg.Record | None:
        query = """
            Select 1 as present from repositories
            where github_account_id = (select id from github_accounts where user_id  = $1)
            and github_repo_id = $2
            LIMIT 1
        """

        return await self.db_client.fetch_row(query, user_id, repo_id) is not None

    async def repo_details_by_user_id(self, user_id: int) -> list[asyncpg.Record]:
        query = """
            SELECT
                id,
                github_repo_id,
                owner_login,
                name,
                full_name,
                default_branch,
                language,
                private
            from repositories
            where github_account_id = (select id from github_accounts where user_id  = $1)
            and is_active = true
        """
        return await self.db_client.fetch(query, user_id)
