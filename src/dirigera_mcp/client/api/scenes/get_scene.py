from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.scene import Scene
from ...types import Response


def _get_kwargs(
    scene_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/scenes/{scene_id}".format(
            scene_id=quote(str(scene_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Scene:
    if response.status_code == 200:
        response_200 = Scene.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Scene]:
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
) -> Response[Error | Scene]:
    """Get a scene

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Scene]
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
) -> Error | Scene | None:
    """Get a scene

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Scene
    """

    return sync_detailed(
        scene_id=scene_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    scene_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Scene]:
    """Get a scene

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Scene]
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
) -> Error | Scene | None:
    """Get a scene

    Args:
        scene_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Scene
    """

    return (
        await asyncio_detailed(
            scene_id=scene_id,
            client=client,
        )
    ).parsed
