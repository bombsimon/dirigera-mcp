from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.identifier import Identifier
from ...models.scene_input import SceneInput
from ...types import Response


def _get_kwargs(
    *,
    body: SceneInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/scenes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Identifier:
    if response.status_code == 200:
        response_200 = Identifier.from_dict(response.json())

        return response_200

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
    *,
    client: AuthenticatedClient | Client,
    body: SceneInput,
) -> Response[Error | Identifier]:
    """Create a scene

     Only `info` is strictly needed. Without `type` the scene becomes a
    `userScene`, and without `triggers` it gets a single `app` trigger. Device
    attributes in `actions` aren't validated. An unknown `type` returns `400`
    listing the allowed values, and an empty body returns `500`.

    Wake up and wind down scenes have no `actions`, their fade is a
    `transitionLight` command.

    Sensor automations are ordinary `customScene`s with `event` triggers: actions
    when a door opens or closes, "while open" (an `undo` trigger on close), and
    phone notifications.

    Args:
        body (SceneInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Identifier]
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
    body: SceneInput,
) -> Error | Identifier | None:
    """Create a scene

     Only `info` is strictly needed. Without `type` the scene becomes a
    `userScene`, and without `triggers` it gets a single `app` trigger. Device
    attributes in `actions` aren't validated. An unknown `type` returns `400`
    listing the allowed values, and an empty body returns `500`.

    Wake up and wind down scenes have no `actions`, their fade is a
    `transitionLight` command.

    Sensor automations are ordinary `customScene`s with `event` triggers: actions
    when a door opens or closes, "while open" (an `undo` trigger on close), and
    phone notifications.

    Args:
        body (SceneInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Identifier
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SceneInput,
) -> Response[Error | Identifier]:
    """Create a scene

     Only `info` is strictly needed. Without `type` the scene becomes a
    `userScene`, and without `triggers` it gets a single `app` trigger. Device
    attributes in `actions` aren't validated. An unknown `type` returns `400`
    listing the allowed values, and an empty body returns `500`.

    Wake up and wind down scenes have no `actions`, their fade is a
    `transitionLight` command.

    Sensor automations are ordinary `customScene`s with `event` triggers: actions
    when a door opens or closes, "while open" (an `undo` trigger on close), and
    phone notifications.

    Args:
        body (SceneInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Identifier]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SceneInput,
) -> Error | Identifier | None:
    """Create a scene

     Only `info` is strictly needed. Without `type` the scene becomes a
    `userScene`, and without `triggers` it gets a single `app` trigger. Device
    attributes in `actions` aren't validated. An unknown `type` returns `400`
    listing the allowed values, and an empty body returns `500`.

    Wake up and wind down scenes have no `actions`, their fade is a
    `transitionLight` command.

    Sensor automations are ordinary `customScene`s with `event` triggers: actions
    when a door opens or closes, "while open" (an `undo` trigger on close), and
    phone notifications.

    Args:
        body (SceneInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Identifier
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
