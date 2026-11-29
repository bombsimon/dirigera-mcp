from collections.abc import Awaitable
from typing import Any, cast
from uuid import UUID

import httpx2

from .client import AuthenticatedClient
from .client.api.activity_log import get_activity_log
from .client.api.device_groups import update_devices_in_room, update_devices_in_set
from .client.api.devices import (
    get_device,
    identify_device,
    list_devices,
    update_device,
)
from .client.api.home import get_home
from .client.api.hub import get_hub_status
from .client.api.rooms import (
    create_room,
    get_room,
    list_rooms,
    move_devices_to_room,
)
from .client.api.scenes import get_scene, list_scenes, trigger_scene, undo_scene
from .client.models.activity import Activity
from .client.models.device import Device
from .client.models.device_attributes_patch import DeviceAttributesPatch
from .client.models.device_patch import DevicePatch
from .client.models.device_set import DeviceSet
from .client.models.error import Error
from .client.models.identifier import Identifier
from .client.models.identify_device_body import IdentifyDeviceBody
from .client.models.move_devices_to_room_body import MoveDevicesToRoomBody
from .client.models.room import Room
from .client.models.room_input import RoomInput
from .client.models.scene import Scene
from .client.types import UNSET, Response


class HubError(Exception):
    pass


class DirigeraHub:
    """The generated client with every kind of failure raised as `HubError`."""

    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    async def list_devices(self) -> list[Device]:
        return await self._call(list_devices.asyncio_detailed(client=self._client))

    async def get_device(self, device_id: str) -> Device:
        return await self._call(
            get_device.asyncio_detailed(device_id, client=self._client)
        )

    async def update_device(self, device_id: str, patch: DevicePatch) -> None:
        await self._call(
            update_device.asyncio_detailed(device_id, client=self._client, body=[patch])
        )

    async def rename_device(self, device_id: str, name: str) -> None:
        attributes = DeviceAttributesPatch(custom_name=name)
        await self.update_device(device_id, DevicePatch(attributes=attributes))

    async def identify_device(self, device_id: str, seconds: int) -> None:
        body = IdentifyDeviceBody(period=seconds)
        await self._call(
            identify_device.asyncio_detailed(device_id, client=self._client, body=body)
        )

    async def update_room_devices(
        self, room_id: UUID, device_type: str, patch: DevicePatch
    ) -> None:
        await self._call(
            update_devices_in_room.asyncio_detailed(
                room_id, client=self._client, body=[patch], device_type=device_type
            )
        )

    async def update_device_set(
        self, device_set_id: UUID, device_type: str, patch: DevicePatch
    ) -> None:
        await self._call(
            update_devices_in_set.asyncio_detailed(
                device_set_id,
                client=self._client,
                body=[patch],
                device_type=device_type,
            )
        )

    async def list_rooms(self) -> list[Room]:
        return await self._call(list_rooms.asyncio_detailed(client=self._client))

    async def get_room(self, room_id: UUID) -> Room:
        return await self._call(get_room.asyncio_detailed(room_id, client=self._client))

    async def create_room(
        self, name: str, icon: str | None, color: str | None
    ) -> Identifier:
        body = RoomInput(name=name, icon=icon or UNSET, color=color or UNSET)

        return await self._call(
            create_room.asyncio_detailed(client=self._client, body=body)
        )

    async def move_devices(self, room_id: UUID, device_ids: list[str]) -> None:
        body = MoveDevicesToRoomBody(device_ids=device_ids)
        await self._call(
            move_devices_to_room.asyncio_detailed(
                room_id, client=self._client, body=body
            )
        )

    async def list_device_sets(self) -> list[DeviceSet]:
        # The hub has no list route for device sets.
        home = await self._call(get_home.asyncio_detailed(client=self._client))

        return home.device_sets or []

    async def list_scenes(self) -> list[Scene]:
        return await self._call(list_scenes.asyncio_detailed(client=self._client))

    async def get_scene(self, scene_id: UUID) -> Scene:
        return await self._call(
            get_scene.asyncio_detailed(scene_id, client=self._client)
        )

    async def trigger_scene(self, scene_id: UUID) -> None:
        await self._call(trigger_scene.asyncio_detailed(scene_id, client=self._client))

    async def undo_scene(self, scene_id: UUID) -> None:
        await self._call(undo_scene.asyncio_detailed(scene_id, client=self._client))

    async def get_status(self) -> dict[str, Any]:
        status = await self._call(get_hub_status.asyncio_detailed(client=self._client))

        return status.to_dict()

    async def get_activity_log(self) -> list[Activity]:
        return await self._call(get_activity_log.asyncio_detailed(client=self._client))

    async def _call[Result](
        self, request: Awaitable[Response[Error | Result]]
    ) -> Result:
        try:
            response = await request
        except httpx2.HTTPError as error:
            raise HubError(f"Can't reach the hub: {error!r}") from error
        except (AttributeError, KeyError, TypeError, ValueError) as error:
            raise HubError(
                f"The hub's response doesn't match the API spec: {error!r}"
            ) from error

        if isinstance(response.parsed, Error) or not response.status_code.is_success:
            raise HubError(self._describe_failure(response))

        return cast(Result, response.parsed)

    @staticmethod
    def _describe_failure(response: Response[Any]) -> str:
        reason = response.status_code.phrase

        if isinstance(response.parsed, Error):
            reason = response.parsed.message or response.parsed.error

        return f"The hub answered {response.status_code.value}: {reason}"
