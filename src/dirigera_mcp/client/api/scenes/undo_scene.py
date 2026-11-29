from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    scene_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/scenes/{scene_id}/undo".format(
            scene_id=quote(str(scene_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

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
    scene_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Undo a scene

     Reverts the last run, allowed within `undoAllowedDuration` seconds of
    triggering. The hub answers `202` even when there is nothing to undo or the
    scene doesn't exist.

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        scene_id=scene_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    scene_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Undo a scene

     Reverts the last run, allowed within `undoAllowedDuration` seconds of
    triggering. The hub answers `202` even when there is nothing to undo or the
    scene doesn't exist.

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        scene_id=scene_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    scene_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Undo a scene

     Reverts the last run, allowed within `undoAllowedDuration` seconds of
    triggering. The hub answers `202` even when there is nothing to undo or the
    scene doesn't exist.

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        scene_id=scene_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    scene_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Undo a scene

     Reverts the last run, allowed within `undoAllowedDuration` seconds of
    triggering. The hub answers `202` even when there is nothing to undo or the
    scene doesn't exist.

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            scene_id=scene_id,
            client=client,
        )
    ).parsed
