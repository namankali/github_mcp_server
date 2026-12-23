from typing import Any
from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.mcpserver.exceptions import ToolError

from app.core.context import AppContext
from app.models.github import GithubRepository
from app.dependencies.authentication_and_authorisation import AuthorizationDependency


def register_github_tools(mcp: MCPServer):

    @mcp.tool()
    async def get_github_repositories(
        ctx: Context[AppContext], user: AuthorizationDependency
    ) -> dict:
        user.require("github:repositories:read")

        app_context = ctx.request_context.lifespan_context

        user_id = user.user_id
        try:
            github_service_result = (
                await app_context.github_service.get_github_repositories(
                    user_id=user_id
                )
            )
        except ToolError as exc:
            raise
        except Exception as exc:
            raise RuntimeError("Failed to retrieve GitHub repositories") from exc

        repositories: list[dict] = []

        for repo in github_service_result:
            repository = GithubRepository.model_validate(repo)
            repositories.append(repository.model_dump())

        return {"repositories": repositories, "total": len(repositories), "status": 200}

    @mcp.tool()
    async def get_repository_details(
        ctx: Context[AppContext], user: AuthorizationDependency, repository_id: int
    ) -> dict:
        user.require("github:repositories:read")

        app_context = ctx.request_context.lifespan_context

        user_id = user.user_id

        allowed = await app_context.github_account_repository.is_user_authorised_to_access_repo(
            user_id=user_id, repo_id=repository_id
        )

        if not allowed:
            return {"message": "User not authorised", "status": 403}

        github_response = await app_context.github_service.get_github_repository(
            user_id=user_id, repo_id=repository_id
        )
        repository = GithubRepository.model_validate(github_response)

        return {"status": 200, "repository_details": repository.model_dump()}

    @mcp.tool()
    async def get_registered_repositories(
        ctx: Context[AppContext], user: AuthorizationDependency
    ) -> dict:
        user.require("github:repositories:read")

        app_context = ctx.request_context.lifespan_context

        user_id = user.user_id

        db_result = await app_context.github_account_repository.repo_details_by_user_id(
            user_id=user_id
        )

        final_response = [
            GithubRepository.model_validate(dict(row)).model_dump() for row in db_result
        ]
        print("final resposne ->>>> ", final_response)
        return {"status": 200, "repository_details": final_response}

    @mcp.tool()
    async def get_unregistered_repositories(
        ctx: Context[AppContext], user: AuthorizationDependency
    ) -> dict:
        user.require("github:repositories:read")

        app_context = ctx.request_context.lifespan_context

        user_id = user.user_id
        
        
