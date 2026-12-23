# import pytest
# from app.github.client import GitHubAPIClient
# from app.core.config import Settings


# @pytest.mark.asyncio
# async def test_successful_request() -> None:
#     async with GitHubAPIClient(settings=Settings()) as github_client:
#         response = await github_client.request(
#             endpoint="/repos/namankali/devops-py-msrv",
#             method="GET",
#         )

#         assert len(list(response.json().keys())) > 0
