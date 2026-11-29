from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.matter_bridge_status import MatterBridgeStatus
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/hub/matter-bridge",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MatterBridgeStatus:
    if response.status_code == 200:
        response_200 = MatterBridgeStatus.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MatterBridgeStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MatterBridgeStatus]:
    """Get the Matter bridge

     Whether the hub's devices are shared with a Matter controller such as Apple
    Home or Google Home. `integrationPairingPayload` and
    `integrationManualPairingCode` are the setup QR payload and code, so treat
    them as secrets. The cloud relay answers `403`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MatterBridgeStatus]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | MatterBridgeStatus | None:
    """Get the Matter bridge

     Whether the hub's devices are shared with a Matter controller such as Apple
    Home or Google Home. `integrationPairingPayload` and
    `integrationManualPairingCode` are the setup QR payload and code, so treat
    them as secrets. The cloud relay answers `403`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MatterBridgeStatus
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MatterBridgeStatus]:
    """Get the Matter bridge

     Whether the hub's devices are shared with a Matter controller such as Apple
    Home or Google Home. `integrationPairingPayload` and
    `integrationManualPairingCode` are the setup QR payload and code, so treat
    them as secrets. The cloud relay answers `403`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MatterBridgeStatus]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | MatterBridgeStatus | None:
    """Get the Matter bridge

     Whether the hub's devices are shared with a Matter controller such as Apple
    Home or Google Home. `integrationPairingPayload` and
    `integrationManualPairingCode` are the setup QR payload and code, so treat
    them as secrets. The cloud relay answers `403`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MatterBridgeStatus
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
