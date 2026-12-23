import asyncio
import httpx
from typing import Any
from collections.abc import AsyncIterator
from app.core.config import Settings


class GitHubAPIClient:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.httpx = None
        self.semaphore = None

    async def __aenter__(self):
        self.semaphore = asyncio.Semaphore(self.settings.github_max_concurrent_requests)

        self.httpx = httpx.AsyncClient(
            base_url=self.settings.github_api_base_url,
            timeout=self.settings.github_timeout,
            headers={
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": self.settings.github_api_version,
            },
            limits=httpx.Limits(
                max_connections=self.settings.github_max_connections,
                max_keepalive_connections=self.settings.github_max_keepalive_connections,
            ),
        )

        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.httpx:
            await self.httpx.aclose()

    async def request(
        self,
        method: str,
        endpoint: str,
        github_token_pat: str,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> httpx.Response:

        if not self.httpx or not self.semaphore:
            raise ValueError("Httpx or semaphore has not been initialised")

        async with self.semaphore:
            response = await self.httpx.request(
                method=method,
                url=endpoint,
                params=params,
                json=json,
                headers={
                    "Authorization": f"Bearer {github_token_pat}",
                },
            )
            return response
