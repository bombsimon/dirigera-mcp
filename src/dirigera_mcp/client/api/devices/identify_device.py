from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.identify_device_body import IdentifyDeviceBody
from ...types import Response


def _get_kwargs(
    device_id: str,
    *,
    body: IdentifyDeviceBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/devices/{device_id}/identify".format(
            device_id=quote(str(device_id), safe=""),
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
    body: IdentifyDeviceBody,
) -> Response[Any | Error]:
    """Blink a device

     Makes the device blink or beep for `period` seconds. Send `0` to stop. The hub
    also accepts an empty object.

    Only `PUT` is routed here. A `PATCH` to this path matches the generic group
    route `/devices/{groupType}/{groupId}` instead and fails with
    `"groupId" must be a valid GUID`.

    Args:
        device_id (str):
        body (IdentifyDeviceBody):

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
    body: IdentifyDeviceBody,
) -> Any | Error | None:
    """Blink a device

     Makes the device blink or beep for `period` seconds. Send `0` to stop. The hub
    also accepts an empty object.

    Only `PUT` is routed here. A `PATCH` to this path matches the generic group
    route `/devices/{groupType}/{groupId}` instead and fails with
    `"groupId" must be a valid GUID`.

    Args:
        device_id (str):
        body (IdentifyDeviceBody):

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
    body: IdentifyDeviceBody,
) -> Response[Any | Error]:
    """Blink a device

     Makes the device blink or beep for `period` seconds. Send `0` to stop. The hub
    also accepts an empty object.

    Only `PUT` is routed here. A `PATCH` to this path matches the generic group
    route `/devices/{groupType}/{groupId}` instead and fails with
    `"groupId" must be a valid GUID`.

    Args:
        device_id (str):
        body (IdentifyDeviceBody):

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
    body: IdentifyDeviceBody,
) -> Any | Error | None:
    """Blink a device

     Makes the device blink or beep for `period` seconds. Send `0` to stop. The hub
    also accepts an empty object.

    Only `PUT` is routed here. A `PATCH` to this path matches the generic group
    route `/devices/{groupType}/{groupId}` instead and fails with
    `"groupId" must be a valid GUID`.

    Args:
        device_id (str):
        body (IdentifyDeviceBody):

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
