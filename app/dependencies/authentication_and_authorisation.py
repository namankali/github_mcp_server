import jwt
import base64
from mcp.server.mcpserver import Resolve, Context
from mcp.server.mcpserver.exceptions import ToolError
from typing import Annotated

from app.core.context import AppContext
from app.models.token import TokenClaims, CurrentUser


def token(ctx: Context[AppContext]) -> str:
    token = (ctx.headers or {}).get("x-user-identity-token")
    if not token:
        raise ToolError("Missing user identity token")
    return token


TokenDependency = Annotated[str, Resolve(token)]


def authentication(ctx: Context[AppContext], token: TokenDependency) -> TokenClaims:
    public_key = ctx.request_context.lifespan_context.settings.token_public_key

    try:
        payload = jwt.decode(
            token,
            key=base64.b64decode(public_key).decode("utf-8"),
            algorithms=["RS256"],
            audience="github-mcp-service",
            issuer="devops-py-service",
            options={
                "require": [
                    "iss",
                    "sub",
                    "aud",
                    "iat",
                    "exp",
                    "jti",
                    "permissions",
                    "tenant_id",
                ],
            },
        )
    except jwt.InvalidTokenError as exc:
        print("Erro: ", exc)
        raise ToolError("Invalid user identity token") from exc

    return TokenClaims.model_validate(payload)


AuthenticationDependency = Annotated[TokenClaims, Resolve(authentication)]


def authorization(claim: AuthenticationDependency) -> CurrentUser:
    return CurrentUser(
        user_id=int(claim.sub),
        permissions=claim.permissions,
    )


AuthorizationDependency = Annotated[CurrentUser, Resolve(authorization)]
