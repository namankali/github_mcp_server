from collections.abc import AsyncIterator
from mcp.server import MCPServer
from contextlib import asynccontextmanager

from app.core.config import Settings
from app.github.client import GitHubAPIClient
from app.core.context import AppContext
from app.database.client_pg import DatabaseClient

from app.data_access.github_account_repository import GithubAccountRepository

from app.services.github_service import GithubService

from app.tools.github_tools import register_github_tools


@asynccontextmanager
async def lifespan(server: MCPServer) -> AsyncIterator[AppContext]:
    settings = Settings()

    async with GitHubAPIClient(settings) as github_client:
        async with DatabaseClient(settings=settings) as db_client:

            # data_access
            github_account_repository = GithubAccountRepository(db_client=db_client)

            # Services
            github_service = GithubService(
                github_client=github_client,
                github_account_repository=github_account_repository,
                encryption_key=settings.github_encryption_key,
            )

            yield AppContext(
                github_client=github_client,
                settings=settings,
                db_client=db_client,
                github_account_repository=github_account_repository,
                github_service=github_service,
            )


mcp = MCPServer("Github MCP Server", lifespan=lifespan)

register_github_tools(mcp=mcp)


@mcp.tool()
async def health_check() -> dict:
    return {"status": "healthy", "service": "github-mcp-service"}


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8005)
