from typing import Any

from app.github.client import GitHubAPIClient
from app.data_access.github_account_repository import GithubAccountRepository
from app.helpers.secret_functions import decrypt_pat_token


class GithubService:
    def __init__(
        self,
        github_client: GitHubAPIClient,
        github_account_repository: GithubAccountRepository,
        encryption_key: str,
    ):
        self.github_client = github_client
        self.github_account_repository = github_account_repository
        self.encryption_key = encryption_key

    async def get_github_repositories(self, user_id: int) -> list[dict[str, Any]]:

        pg_result = await self.github_account_repository.fetch_encrypted_pat(
            user_id=user_id
        )

        if pg_result is None:
            return []

        decrypted_access_token = decrypt_pat_token(
            access_token=pg_result["access_token"],
            iv=pg_result["iv"],
            tag=pg_result["tag"],
            key_=self.encryption_key,
        )

        repos: list[dict[str, Any]] = []
        page = 1
        per_page = 100

        while True:
            try:
                github_result = await self.github_client.request(
                    github_token_pat=decrypted_access_token,
                    method="GET",
                    endpoint="/user/repos",
                    params={
                        "per_page": per_page,
                        "page": page,
                        "affiliation": "owner,collaborator,organization_member",
                    },
                )

                github_result.raise_for_status()

            except Exception as exc:
                status_code = exc.response.status_code

                if status_code == 401:
                    raise ValueError("GitHub authentication failed") from exc

                elif status_code == 403:
                    raise ValueError(
                        "GitHub access forbidden or rate limit exceeded"
                    ) from exc

                elif status_code == 404:
                    raise ValueError("GitHub resource not found") from exc

                else:
                    raise ValueError("GitHub API request failed") from exc

            github_repos = github_result.json()

            repos.extend(github_repos)

            if len(github_repos) < per_page:
                break

            page += 1

        return repos

    async def get_github_repository(
        self, user_id: int, repo_id: int
    ) -> list[dict[str, Any]]:
        pg_result = await self.github_account_repository.fetch_encrypted_pat(
            user_id=user_id
        )

        if pg_result is None:
            return []

        decrypted_access_token = decrypt_pat_token(
            access_token=pg_result["access_token"],
            iv=pg_result["iv"],
            tag=pg_result["tag"],
            key_=self.encryption_key,
        )

        try:
            github_result = await self.github_client.request(
                github_token_pat=decrypted_access_token,
                method="GET",
                endpoint=f"/repositories/{repo_id}",
            )
            
            github_result.raise_for_status()
        except Exception as exc:
            status_code = exc.response.status_code

            if status_code == 401:
                raise ValueError("GitHub authentication failed") from exc

            elif status_code == 403:
                raise ValueError(
                    "GitHub access forbidden or rate limit exceeded"
                ) from exc

            elif status_code == 404:
                raise ValueError("GitHub resource not found") from exc

            else:
                raise ValueError("GitHub API request failed") from exc

        github_result = github_result.json()

        return github_result
