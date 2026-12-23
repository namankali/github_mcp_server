# import pytest
# import asyncio
# import httpx
# from app.github.client import GitHubAPIClient
# from app.core.config import Settings


# @pytest.mark.asyncio
# async def test_uninitialised_client() -> None:
#     github_client = GitHubAPIClient(settings=Settings())
#     with pytest.raises(ValueError, match="Httpx or semaphore has not been initialised"):
#         await github_client.request(
#             endpoint="/repos/namankali/devops-py-msrv",
#             method="GET",
#         )


# @pytest.mark.asyncio
# async def test_concurrent_requests() -> None:
#     settings = Settings()
#     settings.github_max_concurrent_requests = 2

#     active_request = 0
#     max_concurrent_requests = 0

#     async with GitHubAPIClient(settings=settings) as github_client:

#         async def mock_request(method, url, params=None, json=None):
#             nonlocal active_request, max_concurrent_requests

#             active_request += 1

#             max_concurrent_requests = max(max_concurrent_requests, active_request)

#             try:
#                 await asyncio.sleep(0.1)
#                 return httpx.Response(status_code=200, json={"status": "success"})
#             finally:
#                 active_request -= 1

#         # mock request call

#         github_client.httpx.request = mock_request

#         result = await asyncio.gather(
#             *[
#                 github_client.request(
#                     endpoint="/repos/namankali/devops-py-msrv", method="GET"
#                 )
#                 for i in range(6)
#             ]
#         )

#         assert max_concurrent_requests == 2
#         assert len(result) == 6
#         assert active_request == 0


# @pytest.mark.asyncio
# async def test_http_connect_timeout() -> None:
#     settings = Settings()

#     async with GitHubAPIClient(settings=settings) as github_client:

#         async def mock_request(method, url, params=None, json=None):
#             raise httpx.ConnectError("Github is unavailable")

#         github_client.httpx.request = mock_request

#         with pytest.raises(httpx.ConnectError, match="Github is unavailable"):
#             await github_client.request(
#                 endpoint="/repos/namankali/devops-py-msrv", method="GET"
#             )
