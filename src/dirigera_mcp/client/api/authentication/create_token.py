from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.token import Token
from ...models.token_request import TokenRequest
from ...types import Response


def _get_kwargs(
    *,
    body: TokenRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/oauth/token",
    }

    _kwargs["data"] = body.to_dict()
    headers["Content-Type"] = "application/x-www-form-urlencoded"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Token:
    if response.status_code == 200:
        response_200 = Token.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Token]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenRequest,
) -> Response[Error | Token]:
    """Exchange a code for a token

     Second step of pairing. The hub answers with an error until the action button
    on the hub has been pressed, so clients usually retry every second for up to 60
    seconds.

    The token is an ES256 JWT whose `exp` claim is ten years after it was issued,
    so in practice it doesn't expire. A request without a valid body returns
    `500`, not `400`.

    Errors from this operation only have an `error` field, which holds the
    message:

    * `403` `Button not pressed or presence time stamp timed out.` until the
      button is pressed.
    * `403` `Pairing request timed out` once the code is about 60 seconds old.
    * `401` `Invalid authorization code` for an expired or cancelled code.

    Args:
        body (TokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Token]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: TokenRequest,
) -> Error | Token | None:
    """Exchange a code for a token

     Second step of pairing. The hub answers with an error until the action button
    on the hub has been pressed, so clients usually retry every second for up to 60
    seconds.

    The token is an ES256 JWT whose `exp` claim is ten years after it was issued,
    so in practice it doesn't expire. A request without a valid body returns
    `500`, not `400`.

    Errors from this operation only have an `error` field, which holds the
    message:

    * `403` `Button not pressed or presence time stamp timed out.` until the
      button is pressed.
    * `403` `Pairing request timed out` once the code is about 60 seconds old.
    * `401` `Invalid authorization code` for an expired or cancelled code.

    Args:
        body (TokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Token
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenRequest,
) -> Response[Error | Token]:
    """Exchange a code for a token

     Second step of pairing. The hub answers with an error until the action button
    on the hub has been pressed, so clients usually retry every second for up to 60
    seconds.

    The token is an ES256 JWT whose `exp` claim is ten years after it was issued,
    so in practice it doesn't expire. A request without a valid body returns
    `500`, not `400`.

    Errors from this operation only have an `error` field, which holds the
    message:

    * `403` `Button not pressed or presence time stamp timed out.` until the
      button is pressed.
    * `403` `Pairing request timed out` once the code is about 60 seconds old.
    * `401` `Invalid authorization code` for an expired or cancelled code.

    Args:
        body (TokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Token]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TokenRequest,
) -> Error | Token | None:
    """Exchange a code for a token

     Second step of pairing. The hub answers with an error until the action button
    on the hub has been pressed, so clients usually retry every second for up to 60
    seconds.

    The token is an ES256 JWT whose `exp` claim is ten years after it was issued,
    so in practice it doesn't expire. A request without a valid body returns
    `500`, not `400`.

    Errors from this operation only have an `error` field, which holds the
    message:

    * `403` `Button not pressed or presence time stamp timed out.` until the
      button is pressed.
    * `403` `Pairing request timed out` once the code is about 60 seconds old.
    * `401` `Invalid authorization code` for an expired or cancelled code.

    Args:
        body (TokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Token
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
