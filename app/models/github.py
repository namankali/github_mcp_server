from pydantic import BaseModel, ConfigDict, model_validator
from typing import Any


class GithubRepository(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: int
    github_repo_id: int | None = None
    owner_login: str | None = None
    name: str
    default_branch: str
    full_name: str
    language: str | None = None
    private: bool

    @model_validator(mode="before")
    @classmethod
    def validate(cls, data: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(data, dict):
            return data

        if "owner_login" in data:
            data = data.copy()

            data["onwer"] = data.pop("owner_login")

        return data
