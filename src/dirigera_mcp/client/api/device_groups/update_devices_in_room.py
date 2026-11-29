from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.device_patch import DevicePatch
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    room_id: UUID,
    *,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["deviceType"] = device_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/devices/room/{room_id}".format(
            room_id=quote(str(room_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = []
    for componentsschemas_device_patch_list_item_data in body:
        componentsschemas_device_patch_list_item = (
            componentsschemas_device_patch_list_item_data.to_dict()
        )
        _kwargs["json"].append(componentsschemas_device_patch_list_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    room_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Control every device in a room

     The hub routes this as a generic `/devices/{groupType}/{groupId}`, and it
    doesn't validate the group type, the group id or the attributes. A body that
    would fail on `PATCH /devices/{deviceId}`, an unknown room or an unknown group
    type all get `202`.

    It works for settings too, such as `startupOnOff` for every light in a room
    with `deviceType=light`.

    Args:
        room_id (UUID):
        device_type (str | Unset):
        body (list[DevicePatch]): Every known client sends exactly one element. The hub also
            accepts several
            elements, and an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        room_id=room_id,
        body=body,
        device_type=device_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    room_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Any | Error | None:
    """Control every device in a room

     The hub routes this as a generic `/devices/{groupType}/{groupId}`, and it
    doesn't validate the group type, the group id or the attributes. A body that
    would fail on `PATCH /devices/{deviceId}`, an unknown room or an unknown group
    type all get `202`.

    It works for settings too, such as `startupOnOff` for every light in a room
    with `deviceType=light`.

    Args:
        room_id (UUID):
        device_type (str | Unset):
        body (list[DevicePatch]): Every known client sends exactly one element. The hub also
            accepts several
            elements, and an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        room_id=room_id,
        client=client,
        body=body,
        device_type=device_type,
    ).parsed


async def asyncio_detailed(
    room_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Control every device in a room

     The hub routes this as a generic `/devices/{groupType}/{groupId}`, and it
    doesn't validate the group type, the group id or the attributes. A body that
    would fail on `PATCH /devices/{deviceId}`, an unknown room or an unknown group
    type all get `202`.

    It works for settings too, such as `startupOnOff` for every light in a room
    with `deviceType=light`.

    Args:
        room_id (UUID):
        device_type (str | Unset):
        body (list[DevicePatch]): Every known client sends exactly one element. The hub also
            accepts several
            elements, and an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        room_id=room_id,
        body=body,
        device_type=device_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    room_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Any | Error | None:
    """Control every device in a room

     The hub routes this as a generic `/devices/{groupType}/{groupId}`, and it
    doesn't validate the group type, the group id or the attributes. A body that
    would fail on `PATCH /devices/{deviceId}`, an unknown room or an unknown group
    type all get `202`.

    It works for settings too, such as `startupOnOff` for every light in a room
    with `deviceType=light`.

    Args:
        room_id (UUID):
        device_type (str | Unset):
        body (list[DevicePatch]): Every known client sends exactly one element. The hub also
            accepts several
            elements, and an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            room_id=room_id,
            client=client,
            body=body,
            device_type=device_type,
        )
    ).parsed
