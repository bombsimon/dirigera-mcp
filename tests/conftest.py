import json
from typing import Any, ClassVar

import httpx2
import pytest

from dirigera_mcp.config import HubConnection

ROOM_ID = "2d3e4f5a-6b7c-4d8e-9f0a-1b2c3d4e5f6a"
SET_ID = "3d3e4f5a-6b7c-4d8e-9f0a-1b2c3d4e5f6a"
SCENE_ID = "4d3e4f5a-6b7c-4d8e-9f0a-1b2c3d4e5f6a"
UNKNOWN_ID = "5d3e4f5a-6b7c-4d8e-9f0a-1b2c3d4e5f6a"


class FakeHub:
    def __init__(self) -> None:
        self.requests: list[httpx2.Request] = []
        self.responses: dict[tuple[str, str], list[httpx2.Response]] = {}
        self.connection = HubConnection(
            "hub.test", transport=httpx2.MockTransport(self._answer)
        )

    def answer(self, method: str, path: str, status: int, body: Any = None) -> None:
        response = httpx2.Response(status, json=body)
        self.responses.setdefault((method, path), []).append(response)

    @property
    def writes(self) -> list[tuple[str, str, Any]]:
        return [
            (
                request.method,
                request.url.raw_path.decode(),
                json.loads(request.content) if request.content else None,
            )
            for request in self.requests
            if request.method != "GET"
        ]

    def _answer(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        path = request.url.path.removeprefix("/v1")
        responses = self.responses.get((request.method, path))

        if responses:
            return responses.pop(0) if len(responses) > 1 else responses[0]

        if request.method == "GET":
            return httpx2.Response(
                404, json={"error": "Error", "message": "Not found here"}
            )

        return httpx2.Response(202)


class Samples:
    room: ClassVar[dict[str, Any]] = {
        "id": ROOM_ID,
        "name": "Office",
        "color": "ikea_green_no_65",
        "icon": "rooms_desk",
    }
    device_set: ClassVar[dict[str, Any]] = {"id": SET_ID, "name": "Ceiling"}
    scene: ClassVar[dict[str, Any]] = {
        "id": SCENE_ID,
        "info": {"name": "Evening", "icon": "scenes_moon"},
        "type": "userScene",
        "triggers": [{"type": "app"}],
        "actions": [],
        "createdAt": "2026-01-01T12:00:00.000Z",
    }

    @classmethod
    def device(
        cls, device_id: str, device_type: str = "light", **changes: Any
    ) -> dict[str, Any]:
        return {
            "id": device_id,
            "type": device_type,
            "deviceType": device_type,
            "createdAt": "2026-01-01T12:00:00.000Z",
            "isReachable": True,
            "lastSeen": "2026-01-01T12:00:00.000Z",
            "attributes": {
                "customName": f"Name of {device_id}",
                "model": "Model",
                "manufacturer": "IKEA",
                "firmwareVersion": "1",
                "hardwareVersion": "1",
                "serialNumber": "secret-serial",
                "setupCode": "secret-setup",
                "qrCode": "secret-qr",
                "coordinates": {"latitude": 1.5, "longitude": 2.5},
                "isOn": False,
            },
            "capabilities": {
                "canSend": ["isOn"],
                "canReceive": ["isOn", "lightLevel"],
            },
            "room": cls.room,
            "deviceSet": [cls.device_set],
            "remoteLinks": [],
            **changes,
        }


@pytest.fixture
def fake_hub() -> FakeHub:
    hub = FakeHub()
    lamp = Samples.device("lamp")
    outlet = Samples.device("outlet", "outlet")
    other = Samples.device("other", room=None, deviceSet=[])
    del other["room"]
    hub.answer("GET", "/devices", 200, [lamp, outlet, other])
    hub.answer("GET", "/devices/lamp", 200, lamp)
    hub.answer("GET", "/rooms", 200, [Samples.room])
    hub.answer("GET", f"/rooms/{ROOM_ID}", 200, Samples.room)
    hub.answer("GET", "/scenes", 200, [Samples.scene])
    hub.answer("GET", f"/scenes/{SCENE_ID}", 200, Samples.scene)
    hub.answer("GET", "/hub/status", 200, Samples.device("hub", "gateway"))
    hub.answer(
        "GET",
        "/home",
        200,
        {
            "hub": Samples.device("hub", "gateway"),
            "devices": [],
            "rooms": [],
            "scenes": [],
            "deviceSets": [Samples.device_set],
        },
    )
    hub.answer(
        "GET",
        "/activitylog",
        200,
        [{"deviceId": "door", "value": True}, {"deviceId": "leak", "value": True}],
    )

    return hub
