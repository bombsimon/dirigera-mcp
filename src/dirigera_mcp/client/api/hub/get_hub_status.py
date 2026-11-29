from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_hub_status_response_206 import GetHubStatusResponse206
from ...models.hub import Hub
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/hub/status",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetHubStatusResponse206 | Hub:
    if response.status_code == 200:
        response_200 = Hub.from_dict(response.json())

        return response_200

    if response.status_code == 206:
        response_206 = GetHubStatusResponse206.from_dict(response.json())

        return response_206

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetHubStatusResponse206 | Hub]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | GetHubStatusResponse206 | Hub]:
    """Get the hub

     Works without a token too. The hub then answers `206` with only its name, its
    firmware version and the API version, which is enough to identify a hub before
    pairing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetHubStatusResponse206 | Hub]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Error | GetHubStatusResponse206 | Hub | None:
    """Get the hub

     Works without a token too. The hub then answers `206` with only its name, its
    firmware version and the API version, which is enough to identify a hub before
    pairing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetHubStatusResponse206 | Hub
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | GetHubStatusResponse206 | Hub]:
    """Get the hub

     Works without a token too. The hub then answers `206` with only its name, its
    firmware version and the API version, which is enough to identify a hub before
    pairing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetHubStatusResponse206 | Hub]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Error | GetHubStatusResponse206 | Hub | None:
    """Get the hub

     Works without a token too. The hub then answers `206` with only its name, its
    firmware version and the API version, which is enough to identify a hub before
    pairing.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetHubStatusResponse206 | Hub
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
