from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.adaptive_profile_input import AdaptiveProfileInput
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    adaptive_profile_id: UUID,
    *,
    body: AdaptiveProfileInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/adaptive-profiles/{adaptive_profile_id}".format(
            adaptive_profile_id=quote(str(adaptive_profile_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
    adaptive_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AdaptiveProfileInput,
) -> Response[Any | Error]:
    """Update an adaptive profile

     An unknown id still gets `202` and nothing is created.

    Args:
        adaptive_profile_id (UUID):
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        adaptive_profile_id=adaptive_profile_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    adaptive_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AdaptiveProfileInput,
) -> Any | Error | None:
    """Update an adaptive profile

     An unknown id still gets `202` and nothing is created.

    Args:
        adaptive_profile_id (UUID):
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        adaptive_profile_id=adaptive_profile_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    adaptive_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AdaptiveProfileInput,
) -> Response[Any | Error]:
    """Update an adaptive profile

     An unknown id still gets `202` and nothing is created.

    Args:
        adaptive_profile_id (UUID):
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        adaptive_profile_id=adaptive_profile_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    adaptive_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AdaptiveProfileInput,
) -> Any | Error | None:
    """Update an adaptive profile

     An unknown id still gets `202` and nothing is created.

    Args:
        adaptive_profile_id (UUID):
        body (AdaptiveProfileInput): Nothing is required. Unknown fields are ignored. When
            updating, a missing
            `name` keeps the current one, but a missing `adaptiveSchedule` empties the
            schedule.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            adaptive_profile_id=adaptive_profile_id,
            client=client,
            body=body,
        )
    ).parsed
