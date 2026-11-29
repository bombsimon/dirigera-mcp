from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.device_patch import DevicePatch
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    device_id: str,
    *,
    body: list[DevicePatch],
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/devices/{device_id}".format(
            device_id=quote(str(device_id), safe=""),
        ),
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
    device_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
) -> Response[Any | Error]:
    """Control or configure a device

     Changes one or more attributes. The body is an array of patches. Every client
    sends a single element, but the hub accepts several, and an empty array. Only
    attributes listed in the device's `capabilities.canReceive` can be changed.

    `attributes` is validated against a set of allowed shapes. An unknown
    attribute, a wrong type or a value out of range (such as `lightLevel` of `0`,
    `101` or `71.5`) all return `400` with
    `"attributes" does not match any of the allowed types`. Sending the body as a
    single object instead of an array returns `500`.

    This is also how a device is renamed (`customName`), and how the hub is
    renamed and its settings such as `coordinates` are changed, using the hub's
    device id.

    Besides `attributes`, a patch element can carry `room` to move the device
    and `customIcon` to change its icon.

    Args:
        device_id (str):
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
        device_id=device_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
) -> Any | Error | None:
    """Control or configure a device

     Changes one or more attributes. The body is an array of patches. Every client
    sends a single element, but the hub accepts several, and an empty array. Only
    attributes listed in the device's `capabilities.canReceive` can be changed.

    `attributes` is validated against a set of allowed shapes. An unknown
    attribute, a wrong type or a value out of range (such as `lightLevel` of `0`,
    `101` or `71.5`) all return `400` with
    `"attributes" does not match any of the allowed types`. Sending the body as a
    single object instead of an array returns `500`.

    This is also how a device is renamed (`customName`), and how the hub is
    renamed and its settings such as `coordinates` are changed, using the hub's
    device id.

    Besides `attributes`, a patch element can carry `room` to move the device
    and `customIcon` to change its icon.

    Args:
        device_id (str):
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
        device_id=device_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    device_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
) -> Response[Any | Error]:
    """Control or configure a device

     Changes one or more attributes. The body is an array of patches. Every client
    sends a single element, but the hub accepts several, and an empty array. Only
    attributes listed in the device's `capabilities.canReceive` can be changed.

    `attributes` is validated against a set of allowed shapes. An unknown
    attribute, a wrong type or a value out of range (such as `lightLevel` of `0`,
    `101` or `71.5`) all return `400` with
    `"attributes" does not match any of the allowed types`. Sending the body as a
    single object instead of an array returns `500`.

    This is also how a device is renamed (`customName`), and how the hub is
    renamed and its settings such as `coordinates` are changed, using the hub's
    device id.

    Besides `attributes`, a patch element can carry `room` to move the device
    and `customIcon` to change its icon.

    Args:
        device_id (str):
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
        device_id=device_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
) -> Any | Error | None:
    """Control or configure a device

     Changes one or more attributes. The body is an array of patches. Every client
    sends a single element, but the hub accepts several, and an empty array. Only
    attributes listed in the device's `capabilities.canReceive` can be changed.

    `attributes` is validated against a set of allowed shapes. An unknown
    attribute, a wrong type or a value out of range (such as `lightLevel` of `0`,
    `101` or `71.5`) all return `400` with
    `"attributes" does not match any of the allowed types`. Sending the body as a
    single object instead of an array returns `500`.

    This is also how a device is renamed (`customName`), and how the hub is
    renamed and its settings such as `coordinates` are changed, using the hub's
    device id.

    Besides `attributes`, a patch element can carry `room` to move the device
    and `customIcon` to change its icon.

    Args:
        device_id (str):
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
            device_id=device_id,
            client=client,
            body=body,
        )
    ).parsed
