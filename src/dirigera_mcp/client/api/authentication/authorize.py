from http import HTTPStatus
from typing import Any, Literal

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.authorization_code import AuthorizationCode
from ...models.error import Error
from ...types import UNSET, Response


def _get_kwargs(
    *,
    audience: Literal["homesmart.local"],
    response_type: Literal["code"],
    code_challenge: str,
    code_challenge_method: Literal["S256"],
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["audience"] = audience

    params["response_type"] = response_type

    params["code_challenge"] = code_challenge

    params["code_challenge_method"] = code_challenge_method

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/oauth/authorize",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AuthorizationCode | Error:
    if response.status_code == 200:
        response_200 = AuthorizationCode.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AuthorizationCode | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    audience: Literal["homesmart.local"],
    response_type: Literal["code"],
    code_challenge: str,
    code_challenge_method: Literal["S256"],
) -> Response[AuthorizationCode | Error]:
    """Start pairing

     First step of pairing, an OAuth 2 authorization code flow with PKCE. Generate a
    random code verifier, send its SHA-256 base64url challenge and keep the
    returned code. Then press the action button on the bottom of the hub and call
    `POST /oauth/token` within 60 seconds.

    Args:
        audience (Literal['homesmart.local']):
        response_type (Literal['code']):
        code_challenge (str):
        code_challenge_method (Literal['S256']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthorizationCode | Error]
    """

    kwargs = _get_kwargs(
        audience=audience,
        response_type=response_type,
        code_challenge=code_challenge,
        code_challenge_method=code_challenge_method,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    audience: Literal["homesmart.local"],
    response_type: Literal["code"],
    code_challenge: str,
    code_challenge_method: Literal["S256"],
) -> AuthorizationCode | Error | None:
    """Start pairing

     First step of pairing, an OAuth 2 authorization code flow with PKCE. Generate a
    random code verifier, send its SHA-256 base64url challenge and keep the
    returned code. Then press the action button on the bottom of the hub and call
    `POST /oauth/token` within 60 seconds.

    Args:
        audience (Literal['homesmart.local']):
        response_type (Literal['code']):
        code_challenge (str):
        code_challenge_method (Literal['S256']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthorizationCode | Error
    """

    return sync_detailed(
        client=client,
        audience=audience,
        response_type=response_type,
        code_challenge=code_challenge,
        code_challenge_method=code_challenge_method,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    audience: Literal["homesmart.local"],
    response_type: Literal["code"],
    code_challenge: str,
    code_challenge_method: Literal["S256"],
) -> Response[AuthorizationCode | Error]:
    """Start pairing

     First step of pairing, an OAuth 2 authorization code flow with PKCE. Generate a
    random code verifier, send its SHA-256 base64url challenge and keep the
    returned code. Then press the action button on the bottom of the hub and call
    `POST /oauth/token` within 60 seconds.

    Args:
        audience (Literal['homesmart.local']):
        response_type (Literal['code']):
        code_challenge (str):
        code_challenge_method (Literal['S256']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthorizationCode | Error]
    """

    kwargs = _get_kwargs(
        audience=audience,
        response_type=response_type,
        code_challenge=code_challenge,
        code_challenge_method=code_challenge_method,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    audience: Literal["homesmart.local"],
    response_type: Literal["code"],
    code_challenge: str,
    code_challenge_method: Literal["S256"],
) -> AuthorizationCode | Error | None:
    """Start pairing

     First step of pairing, an OAuth 2 authorization code flow with PKCE. Generate a
    random code verifier, send its SHA-256 base64url challenge and keep the
    returned code. Then press the action button on the bottom of the hub and call
    `POST /oauth/token` within 60 seconds.

    Args:
        audience (Literal['homesmart.local']):
        response_type (Literal['code']):
        code_challenge (str):
        code_challenge_method (Literal['S256']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthorizationCode | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            audience=audience,
            response_type=response_type,
            code_challenge=code_challenge,
            code_challenge_method=code_challenge_method,
        )
    ).parsed
