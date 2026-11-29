import asyncio
from typing import Any

import httpx2
import pytest
from mcp import Client
from mcp.types import CallToolResult

from conftest import ROOM_ID, SCENE_ID, SET_ID, UNKNOWN_ID, FakeHub
from dirigera_mcp.config import HubConnection
from dirigera_mcp.server import DirigeraServer


class ToolCaller:
    @staticmethod
    def call(
        connection: HubConnection, name: str, arguments: dict[str, Any]
    ) -> CallToolResult:
        async def run() -> CallToolResult:
            server = DirigeraServer(connection.authenticated_client("token")).build()

            async with Client(server) as client:
                return await client.call_tool(name, arguments)

        return asyncio.run(run())

    @classmethod
    def succeed(cls, hub: FakeHub, name: str, /, **arguments: Any) -> Any:
        result = cls.call(hub.connection, name, arguments)
        assert not result.is_error, result.content
        content = result.structured_content

        if isinstance(content, dict) and set(content) == {"result"}:
            return content["result"]

        return content

    @classmethod
    def fail(cls, hub: FakeHub, name: str, /, **arguments: Any) -> str:
        result = cls.call(hub.connection, name, arguments)
        assert result.is_error

        return str(result.content)


class TestReading:
    def test_lists_devices_by_room_and_type(self, fake_hub: FakeHub) -> None:
        devices = ToolCaller.succeed(
            fake_hub, "list_devices", room_id=ROOM_ID, device_type="light"
        )

        assert [device["id"] for device in devices] == ["lamp"]
        assert devices[0]["state"] == {"isOn": False}
        assert fake_hub.requests[0].headers["Authorization"] == "Bearer token"

    @pytest.mark.parametrize(
        ("tool", "arguments"),
        [
            ("list_devices", {}),
            ("get_device", {"device_id": "lamp"}),
            ("get_hub_status", {}),
        ],
    )
    def test_hides_private_attributes(
        self, fake_hub: FakeHub, tool: str, arguments: dict[str, Any]
    ) -> None:
        result = str(ToolCaller.succeed(fake_hub, tool, **arguments))

        assert "secret" not in result
        assert "latitude" not in result

    @pytest.mark.parametrize(
        ("tool", "expected_id"),
        [
            ("list_rooms", ROOM_ID),
            ("list_device_sets", SET_ID),
            ("list_scenes", SCENE_ID),
        ],
    )
    def test_lists_ids(self, fake_hub: FakeHub, tool: str, expected_id: str) -> None:
        assert ToolCaller.succeed(fake_hub, tool)[0]["id"] == expected_id

    def test_filters_activity_log(self, fake_hub: FakeHub) -> None:
        log = ToolCaller.succeed(fake_hub, "get_activity_log", device_id="leak")

        assert [activity["deviceId"] for activity in log] == ["leak"]

    def test_gets_scene(self, fake_hub: FakeHub) -> None:
        scene = ToolCaller.succeed(fake_hub, "get_scene", scene_id=SCENE_ID)

        assert scene["info"]["name"] == "Evening"


class TestChanging:
    def test_controls_device(self, fake_hub: FakeHub) -> None:
        result = ToolCaller.succeed(
            fake_hub,
            "control_device",
            device_id="lamp",
            changes={"is_on": False, "light_level": 40},
            transition_milliseconds=0,
        )

        patch = {"attributes": {"isOn": False, "lightLevel": 40}, "transitionTime": 0}
        assert fake_hub.writes == [("PATCH", "/v1/devices/lamp", [patch])]
        assert result["devices"] == ["Name of lamp"]

    @pytest.mark.parametrize(
        ("tool", "arguments", "path"),
        [
            ("control_room", {"room_id": ROOM_ID}, f"room/{ROOM_ID}"),
            ("control_device_set", {"device_set_id": SET_ID}, f"set/{SET_ID}"),
        ],
    )
    def test_controls_group(
        self, fake_hub: FakeHub, tool: str, arguments: dict[str, Any], path: str
    ) -> None:
        result = ToolCaller.succeed(
            fake_hub,
            tool,
            device_type="light",
            changes={"is_on": True},
            **arguments,
        )

        expected = (
            "PATCH",
            f"/v1/devices/{path}?deviceType=light",
            [{"attributes": {"isOn": True}}],
        )
        assert fake_hub.writes == [expected]
        assert result["devices"] == ["Name of lamp"]

    @pytest.mark.parametrize(
        ("tool", "arguments", "method", "path", "body"),
        [
            (
                "identify_device",
                {"device_id": "lamp", "seconds": 0},
                "PUT",
                "/devices/lamp/identify",
                {"period": 0},
            ),
            (
                "rename_device",
                {"device_id": "lamp", "name": "Desk"},
                "PATCH",
                "/devices/lamp",
                [{"attributes": {"customName": "Desk"}}],
            ),
            (
                "move_devices_to_room",
                {"room_id": ROOM_ID, "device_ids": ["lamp"]},
                "PATCH",
                f"/rooms/{ROOM_ID}/devices",
                {"deviceIds": ["lamp"]},
            ),
            (
                "trigger_scene",
                {"scene_id": SCENE_ID},
                "POST",
                f"/scenes/{SCENE_ID}/trigger",
                None,
            ),
            (
                "undo_scene",
                {"scene_id": SCENE_ID},
                "POST",
                f"/scenes/{SCENE_ID}/undo",
                None,
            ),
        ],
    )
    def test_sends_request(
        self,
        fake_hub: FakeHub,
        tool: str,
        arguments: dict[str, Any],
        method: str,
        path: str,
        body: Any,
    ) -> None:
        ToolCaller.succeed(fake_hub, tool, **arguments)

        assert fake_hub.writes == [(method, f"/v1{path}", body)]

    def test_creates_room(self, fake_hub: FakeHub) -> None:
        fake_hub.answer("POST", "/rooms", 202, {"id": ROOM_ID})

        assert ToolCaller.succeed(fake_hub, "create_room", name="Den") == {
            "id": ROOM_ID
        }
        assert fake_hub.writes == [("POST", "/v1/rooms", {"name": "Den"})]


class TestRejecting:
    @pytest.mark.parametrize(
        "changes",
        [
            {},
            {"light_level": 0},
            {"color_hue": 10},
            {"color_hue": 10, "color_saturation": 1, "color_temperature": 2700},
            {"unknown": 1},
            {"volume": 50},
        ],
    )
    def test_invalid_changes_are_not_sent(
        self, fake_hub: FakeHub, changes: dict[str, Any]
    ) -> None:
        ToolCaller.fail(
            fake_hub,
            "control_room",
            room_id=ROOM_ID,
            device_type="light",
            changes=changes,
        )

        assert fake_hub.writes == []

    @pytest.mark.parametrize(
        ("tool", "arguments"),
        [
            (
                "control_room",
                {
                    "room_id": UNKNOWN_ID,
                    "device_type": "light",
                    "changes": {"is_on": True},
                },
            ),
            ("trigger_scene", {"scene_id": UNKNOWN_ID}),
            ("undo_scene", {"scene_id": UNKNOWN_ID}),
            (
                "move_devices_to_room",
                {"room_id": UNKNOWN_ID, "device_ids": ["lamp"]},
            ),
        ],
    )
    def test_unknown_targets_are_not_written(
        self, fake_hub: FakeHub, tool: str, arguments: dict[str, Any]
    ) -> None:
        ToolCaller.fail(fake_hub, tool, **arguments)

        assert fake_hub.writes == []

    def test_reports_the_hubs_message(self, fake_hub: FakeHub) -> None:
        message = ToolCaller.fail(fake_hub, "get_device", device_id="missing")

        assert "404: Not found here" in message

    def test_reports_a_response_outside_the_spec(self, fake_hub: FakeHub) -> None:
        fake_hub.answer("GET", "/devices/odd", 200, {"id": "odd"})

        message = ToolCaller.fail(fake_hub, "get_device", device_id="odd")

        assert "doesn't match the API spec" in message

    def test_reports_an_unreachable_hub(self) -> None:
        def refuse(request: httpx2.Request) -> httpx2.Response:
            raise httpx2.ConnectError("refused", request=request)

        connection = HubConnection("hub", transport=httpx2.MockTransport(refuse))
        result = ToolCaller.call(connection, "list_devices", {})

        assert result.is_error
        assert "Can't reach the hub" in str(result.content)
