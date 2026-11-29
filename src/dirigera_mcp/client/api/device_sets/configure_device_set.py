from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configure_device_set_body import ConfigureDeviceSetBody
from ...models.error import Error
from ...models.identifier import Identifier
from ...types import Response


def _get_kwargs(
    device_set_id: UUID,
    *,
    body: ConfigureDeviceSetBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/device-set/{device_set_id}/configuration".format(
            device_set_id=quote(str(device_set_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Identifier:
    if response.status_code == 202:
        response_202 = Identifier.from_dict(response.json())

        return response_202

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Identifier]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_set_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ConfigureDeviceSetBody,
) -> Response[Error | Identifier]:
    """Choose the devices in a device set

     Replaces the members of the set. Send an empty `deviceIds` to empty it. An
    unknown device id returns `400` with `Invalid device id`, and a body without
    `deviceIds` returns `500`.

    Args:
        device_set_id (UUID):
        body (ConfigureDeviceSetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Identifier]
    """

    kwargs = _get_kwargs(
        device_set_id=device_set_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_set_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ConfigureDeviceSetBody,
) -> Error | Identifier | None:
    """Choose the devices in a device set

     Replaces the members of the set. Send an empty `deviceIds` to empty it. An
    unknown device id returns `400` with `Invalid device id`, and a body without
    `deviceIds` returns `500`.

    Args:
        device_set_id (UUID):
        body (ConfigureDeviceSetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Identifier
    """

    return sync_detailed(
        device_set_id=device_set_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    device_set_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ConfigureDeviceSetBody,
) -> Response[Error | Identifier]:
    """Choose the devices in a device set

     Replaces the members of the set. Send an empty `deviceIds` to empty it. An
    unknown device id returns `400` with `Invalid device id`, and a body without
    `deviceIds` returns `500`.

    Args:
        device_set_id (UUID):
        body (ConfigureDeviceSetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Identifier]
    """

    kwargs = _get_kwargs(
        device_set_id=device_set_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_set_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ConfigureDeviceSetBody,
) -> Error | Identifier | None:
    """Choose the devices in a device set

     Replaces the members of the set. Send an empty `deviceIds` to empty it. An
    unknown device id returns `400` with `Invalid device id`, and a body without
    `deviceIds` returns `500`.

    Args:
        device_set_id (UUID):
        body (ConfigureDeviceSetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Identifier
    """

    return (
        await asyncio_detailed(
            device_set_id=device_set_id,
            client=client,
            body=body,
        )
    ).parsed
