from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.adaptive_profile_input import AdaptiveProfileInput
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AdaptiveProfileInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/adaptive-profiles",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdaptiveProfileInput | Error:
    if response.status_code == 202:
        response_202 = AdaptiveProfileInput.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AdaptiveProfileInput | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdaptiveProfileInput,
) -> Response[AdaptiveProfileInput | Error]:
    """Create an adaptive profile

     Nothing in the body is required, so `{}` creates an empty, nameless
    profile. An entry with an invalid `startTime` or `lightLevel` returns a bare
    `400` with `Bad request`. The response echoes the request body, without the
    id when none was sent. The new profile arrives as an
    `adaptiveProfileCreated` event.

    Args:
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdaptiveProfileInput | Error]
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
    body: AdaptiveProfileInput,
) -> AdaptiveProfileInput | Error | None:
    """Create an adaptive profile

     Nothing in the body is required, so `{}` creates an empty, nameless
    profile. An entry with an invalid `startTime` or `lightLevel` returns a bare
    `400` with `Bad request`. The response echoes the request body, without the
    id when none was sent. The new profile arrives as an
    `adaptiveProfileCreated` event.

    Args:
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdaptiveProfileInput | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdaptiveProfileInput,
) -> Response[AdaptiveProfileInput | Error]:
    """Create an adaptive profile

     Nothing in the body is required, so `{}` creates an empty, nameless
    profile. An entry with an invalid `startTime` or `lightLevel` returns a bare
    `400` with `Bad request`. The response echoes the request body, without the
    id when none was sent. The new profile arrives as an
    `adaptiveProfileCreated` event.

    Args:
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdaptiveProfileInput | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AdaptiveProfileInput,
) -> AdaptiveProfileInput | Error | None:
    """Create an adaptive profile

     Nothing in the body is required, so `{}` creates an empty, nameless
    profile. An entry with an invalid `startTime` or `lightLevel` returns a bare
    `400` with `Bad request`. The response echoes the request body, without the
    id when none was sent. The new profile arrives as an
    `adaptiveProfileCreated` event.

    Args:
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdaptiveProfileInput | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
