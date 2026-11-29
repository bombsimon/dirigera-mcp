from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.step_light_level_body import StepLightLevelBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    target_id: str,
    *,
    body: StepLightLevelBody,
    device_type: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["deviceType"] = device_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/step/{target_id}".format(
            target_id=quote(str(target_id), safe=""),
        ),
        "params": params,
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
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StepLightLevelBody,
    device_type: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Step the light level up or down

     Relative dimming, as done by holding a button on a remote. Verified with a
    device, a room and a device set as the target. A body without `type` and
    `stepSize` returns `400` with `Non valid request`.

    Args:
        target_id (str):
        device_type (str | Unset):
        body (StepLightLevelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        target_id=target_id,
        body=body,
        device_type=device_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StepLightLevelBody,
    device_type: str | Unset = UNSET,
) -> Any | Error | None:
    """Step the light level up or down

     Relative dimming, as done by holding a button on a remote. Verified with a
    device, a room and a device set as the target. A body without `type` and
    `stepSize` returns `400` with `Non valid request`.

    Args:
        target_id (str):
        device_type (str | Unset):
        body (StepLightLevelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        target_id=target_id,
        client=client,
        body=body,
        device_type=device_type,
    ).parsed


async def asyncio_detailed(
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StepLightLevelBody,
    device_type: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Step the light level up or down

     Relative dimming, as done by holding a button on a remote. Verified with a
    device, a room and a device set as the target. A body without `type` and
    `stepSize` returns `400` with `Non valid request`.

    Args:
        target_id (str):
        device_type (str | Unset):
        body (StepLightLevelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        target_id=target_id,
        body=body,
        device_type=device_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StepLightLevelBody,
    device_type: str | Unset = UNSET,
) -> Any | Error | None:
    """Step the light level up or down

     Relative dimming, as done by holding a button on a remote. Verified with a
    device, a room and a device set as the target. A body without `type` and
    `stepSize` returns `400` with `Non valid request`.

    Args:
        target_id (str):
        device_type (str | Unset):
        body (StepLightLevelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            target_id=target_id,
            client=client,
            body=body,
            device_type=device_type,
        )
    ).parsed
