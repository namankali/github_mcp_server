from pydantic import BaseModel, ConfigDict


class TokenClaims(BaseModel):
    model_config = ConfigDict(extra="forbid")
    iss: str
    sub: str
    aud: list[str]
    iat: int
    exp: int
    jti: str
    tenant_id: str
    permissions: list[str]


class CurrentUser(BaseModel):
    user_id: int
    # name: str
    permissions: list[str]

    def require(self, permission: str) -> None:
        if permission not in self.permissions:
            raise ValueError("Permission denied")
