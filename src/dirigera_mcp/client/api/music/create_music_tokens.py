from http import HTTPStatus
from typing import Any, cast

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_music_tokens_body import CreateMusicTokensBody
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateMusicTokensBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/music/tokens",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error:
    if 200 <= response.status_code <= 299:
        response_2xx = cast(Any, None)
        return response_2xx

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateMusicTokensBody,
) -> Response[Any | Error]:
    """Hand music service tokens to the hub

     The body and purpose aren't known yet. It's presumably how the app passes
    Sonos or streaming service credentials to the hub. An empty object returns
    `400` with only `Bad request`, so the validation error gives nothing away.

    Args:
        body (CreateMusicTokensBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: CreateMusicTokensBody,
) -> Any | Error | None:
    """Hand music service tokens to the hub

     The body and purpose aren't known yet. It's presumably how the app passes
    Sonos or streaming service credentials to the hub. An empty object returns
    `400` with only `Bad request`, so the validation error gives nothing away.

    Args:
        body (CreateMusicTokensBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateMusicTokensBody,
) -> Response[Any | Error]:
    """Hand music service tokens to the hub

     The body and purpose aren't known yet. It's presumably how the app passes
    Sonos or streaming service credentials to the hub. An empty object returns
    `400` with only `Bad request`, so the validation error gives nothing away.

    Args:
        body (CreateMusicTokensBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateMusicTokensBody,
) -> Any | Error | None:
    """Hand music service tokens to the hub

     The body and purpose aren't known yet. It's presumably how the app passes
    Sonos or streaming service credentials to the hub. An empty object returns
    `400` with only `Bad request`, so the validation error gives nothing away.

    Args:
        body (CreateMusicTokensBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
