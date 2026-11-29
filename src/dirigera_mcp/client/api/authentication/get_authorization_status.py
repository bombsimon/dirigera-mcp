from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_authorization_status_response_2xx import (
    GetAuthorizationStatusResponse2XX,
)
from ...types import Response


def _get_kwargs(
    transaction_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/oauth/authorize/{transaction_id}".format(
            transaction_id=quote(str(transaction_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetAuthorizationStatusResponse2XX:
    if 200 <= response.status_code <= 299:
        response_2xx = GetAuthorizationStatusResponse2XX.from_dict(response.json())

        return response_2xx

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetAuthorizationStatusResponse2XX]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | GetAuthorizationStatusResponse2XX]:
    """Poll an authorization transaction

     The response format isn't known yet, and neither is where the transaction id
    comes from. It's not the pairing code: passing that returns `401` with
    `Invalid transaction id`. Unlike the rest of pairing, this needs a token.

    Args:
        transaction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAuthorizationStatusResponse2XX]
    """

    kwargs = _get_kwargs(
        transaction_id=transaction_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | GetAuthorizationStatusResponse2XX | None:
    """Poll an authorization transaction

     The response format isn't known yet, and neither is where the transaction id
    comes from. It's not the pairing code: passing that returns `401` with
    `Invalid transaction id`. Unlike the rest of pairing, this needs a token.

    Args:
        transaction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAuthorizationStatusResponse2XX
    """

    return sync_detailed(
        transaction_id=transaction_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | GetAuthorizationStatusResponse2XX]:
    """Poll an authorization transaction

     The response format isn't known yet, and neither is where the transaction id
    comes from. It's not the pairing code: passing that returns `401` with
    `Invalid transaction id`. Unlike the rest of pairing, this needs a token.

    Args:
        transaction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAuthorizationStatusResponse2XX]
    """

    kwargs = _get_kwargs(
        transaction_id=transaction_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | GetAuthorizationStatusResponse2XX | None:
    """Poll an authorization transaction

     The response format isn't known yet, and neither is where the transaction id
    comes from. It's not the pairing code: passing that returns `401` with
    `Invalid transaction id`. Unlike the rest of pairing, this needs a token.

    Args:
        transaction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAuthorizationStatusResponse2XX
    """

    return (
        await asyncio_detailed(
            transaction_id=transaction_id,
            client=client,
        )
    ).parsed
