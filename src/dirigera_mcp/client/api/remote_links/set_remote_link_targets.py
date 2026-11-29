from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.identifier import Identifier
from ...models.set_remote_link_targets_body import SetRemoteLinkTargetsBody
from ...types import Response


def _get_kwargs(
    remote_link_id: str,
    *,
    body: SetRemoteLinkTargetsBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/remoteLinks/{remote_link_id}/targets".format(
            remote_link_id=quote(str(remote_link_id), safe=""),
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
    remote_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRemoteLinkTargetsBody,
) -> Response[Error | Identifier]:
    """Choose what a remote or sensor controls

     Replaces the targets. This covers remotes, motion sensors and each button of
    a multi-button device, which has its own id such as `<uuid>_6`. An unknown
    remote or target id returns `400` with `Invalid device id`.

    Args:
        remote_link_id (str):
        body (SetRemoteLinkTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Identifier]
    """

    kwargs = _get_kwargs(
        remote_link_id=remote_link_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    remote_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRemoteLinkTargetsBody,
) -> Error | Identifier | None:
    """Choose what a remote or sensor controls

     Replaces the targets. This covers remotes, motion sensors and each button of
    a multi-button device, which has its own id such as `<uuid>_6`. An unknown
    remote or target id returns `400` with `Invalid device id`.

    Args:
        remote_link_id (str):
        body (SetRemoteLinkTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Identifier
    """

    return sync_detailed(
        remote_link_id=remote_link_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    remote_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRemoteLinkTargetsBody,
) -> Response[Error | Identifier]:
    """Choose what a remote or sensor controls

     Replaces the targets. This covers remotes, motion sensors and each button of
    a multi-button device, which has its own id such as `<uuid>_6`. An unknown
    remote or target id returns `400` with `Invalid device id`.

    Args:
        remote_link_id (str):
        body (SetRemoteLinkTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Identifier]
    """

    kwargs = _get_kwargs(
        remote_link_id=remote_link_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    remote_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRemoteLinkTargetsBody,
) -> Error | Identifier | None:
    """Choose what a remote or sensor controls

     Replaces the targets. This covers remotes, motion sensors and each button of
    a multi-button device, which has its own id such as `<uuid>_6`. An unknown
    remote or target id returns `400` with `Invalid device id`.

    Args:
        remote_link_id (str):
        body (SetRemoteLinkTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Identifier
    """

    return (
        await asyncio_detailed(
            remote_link_id=remote_link_id,
            client=client,
            body=body,
        )
    ).parsed
