from http import HTTPStatus
from typing import Any, cast

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.device_patch import DevicePatch
from ...models.error import Error
from ...types import UNSET, Response


def _get_kwargs(
    *,
    body: list[DevicePatch],
    device_type: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["deviceType"] = device_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/devices/all",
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
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str,
) -> Response[Any | Error]:
    """Control every device of a type

     Changes every device of `deviceType` in the home, such as every outlet with
    `deviceType=outlet`.

    Args:
        device_type (str): A device type such as `light` or `outlet`.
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
        body=body,
        device_type=device_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str,
) -> Any | Error | None:
    """Control every device of a type

     Changes every device of `deviceType` in the home, such as every outlet with
    `deviceType=outlet`.

    Args:
        device_type (str): A device type such as `light` or `outlet`.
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
        client=client,
        body=body,
        device_type=device_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str,
) -> Response[Any | Error]:
    """Control every device of a type

     Changes every device of `deviceType` in the home, such as every outlet with
    `deviceType=outlet`.

    Args:
        device_type (str): A device type such as `light` or `outlet`.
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
        body=body,
        device_type=device_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: list[DevicePatch],
    device_type: str,
) -> Any | Error | None:
    """Control every device of a type

     Changes every device of `deviceType` in the home, such as every outlet with
    `deviceType=outlet`.

    Args:
        device_type (str): A device type such as `light` or `outlet`.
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
            client=client,
            body=body,
            device_type=device_type,
        )
    ).parsed
