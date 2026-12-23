from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", case_sensitive=False, env_file_encoding="utf-8", extra="ignore"
    )

    github_api_base_url: str
    github_api_version: str
    github_timeout: int
    github_max_connections: int
    github_max_keepalive_connections: int
    github_max_concurrent_requests: int

    token_private_key: str
    token_public_key: str

    pg_user: str = Field(validation_alias="PGUSER")
    pg_password: str = Field(validation_alias="PGPASSWORD")
    pg_host: str = Field(validation_alias="PGHOST")
    pg_url: str = Field(validation_alias="DATABASE_URL")
    pg_port: int = Field(default=5432, validation_alias="PGPORT")
    pg_database: str = Field(validation_alias="PGDATABASE")
    pg_sslmode: str = Field(default="require", validation_alias="PGSSLMODE")
    pg_min_pool_size: int = 2
    pg_max_pool_size: int = 10
    pg_command_timeout: float = 10.0

    github_encryption_algo: str
    github_encryption_key: str
