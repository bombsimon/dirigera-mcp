from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.device_patch import DevicePatch
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    audio_group_id: str,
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
        "url": "/devices/audio_group/{audio_group_id}".format(
            audio_group_id=quote(str(audio_group_id), safe=""),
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
    audio_group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Control every speaker in an audio group

    Args:
        audio_group_id (str):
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
        audio_group_id=audio_group_id,
        body=body,
        device_type=device_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    audio_group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Any | Error | None:
    """Control every speaker in an audio group

    Args:
        audio_group_id (str):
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
        audio_group_id=audio_group_id,
        client=client,
        body=body,
        device_type=device_type,
    ).parsed


async def asyncio_detailed(
    audio_group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Control every speaker in an audio group

    Args:
        audio_group_id (str):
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
        audio_group_id=audio_group_id,
        body=body,
        device_type=device_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    audio_group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str | Unset = UNSET,
) -> Any | Error | None:
    """Control every speaker in an audio group

    Args:
        audio_group_id (str):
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
            audio_group_id=audio_group_id,
            client=client,
            body=body,
            device_type=device_type,
        )
    ).parsed
