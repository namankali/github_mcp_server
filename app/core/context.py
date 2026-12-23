from dataclasses import dataclass
from app.core.config import Settings
from app.github.client import GitHubAPIClient
from app.database.client_pg import DatabaseClient
from app.services.github_service import GithubService
from app.data_access.github_account_repository import GithubAccountRepository


@dataclass
class AppContext:
    settings: Settings
    github_client: GitHubAPIClient
    db_client: DatabaseClient
    github_account_repository: GithubAccountRepository
    github_service: GithubService
