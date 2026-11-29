from http import HTTPStatus
from typing import Any, cast

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.cancel_authorization_body import CancelAuthorizationBody
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CancelAuthorizationBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/oauth/authorize",
    }

    _kwargs["data"] = body.to_dict()
    headers["Content-Type"] = "application/x-www-form-urlencoded"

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
    *,
    client: AuthenticatedClient | Client,
    body: CancelAuthorizationBody,
) -> Response[Any | Error]:
    """Cancel pairing

     Cancels a pending authorization started with `GET /oauth/authorize`.

    The hub routes this as `DELETE`, not `POST` as some clients send it. The body
    must be form encoded. Without it, or with the same fields as JSON or query
    parameters, the hub answers `400` with the message `[object Object]`. After
    cancelling, `POST /oauth/token` with the code returns `401`.

    Args:
        body (CancelAuthorizationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CancelAuthorizationBody,
) -> Any | Error | None:
    """Cancel pairing

     Cancels a pending authorization started with `GET /oauth/authorize`.

    The hub routes this as `DELETE`, not `POST` as some clients send it. The body
    must be form encoded. Without it, or with the same fields as JSON or query
    parameters, the hub answers `400` with the message `[object Object]`. After
    cancelling, `POST /oauth/token` with the code returns `401`.

    Args:
        body (CancelAuthorizationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CancelAuthorizationBody,
) -> Response[Any | Error]:
    """Cancel pairing

     Cancels a pending authorization started with `GET /oauth/authorize`.

    The hub routes this as `DELETE`, not `POST` as some clients send it. The body
    must be form encoded. Without it, or with the same fields as JSON or query
    parameters, the hub answers `400` with the message `[object Object]`. After
    cancelling, `POST /oauth/token` with the code returns `401`.

    Args:
        body (CancelAuthorizationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CancelAuthorizationBody,
) -> Any | Error | None:
    """Cancel pairing

     Cancels a pending authorization started with `GET /oauth/authorize`.

    The hub routes this as `DELETE`, not `POST` as some clients send it. The body
    must be form encoded. Without it, or with the same fields as JSON or query
    parameters, the hub answers `400` with the message `[object Object]`. After
    cancelling, `POST /oauth/token` with the code returns `401`.

    Args:
        body (CancelAuthorizationBody):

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
        )
    ).parsed
