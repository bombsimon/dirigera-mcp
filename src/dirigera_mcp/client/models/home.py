from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adaptive_profile import AdaptiveProfile
    from ..models.device import Device
    from ..models.device_set import DeviceSet
    from ..models.hub import Hub
    from ..models.music import Music
    from ..models.room import Room
    from ..models.scene import Scene
    from ..models.user import User


T = TypeVar("T", bound="Home")


@_attrs_define
class Home:
    """
    Attributes:
        hub (Hub): The hub, as returned by `GET /hub/status` and in `GET /home`.
        devices (list[Device]):
        scenes (list[Scene]):
        rooms (list[Room]):
        user (User | Unset):
        users (list[User] | Unset):
        device_sets (list[DeviceSet] | Unset):
        music (Music | Unset):
        adaptive_profiles (list[AdaptiveProfile] | Unset):
    """

    hub: Hub
    devices: list[Device]
    scenes: list[Scene]
    rooms: list[Room]
    user: User | Unset = UNSET
    users: list[User] | Unset = UNSET
    device_sets: list[DeviceSet] | Unset = UNSET
    music: Music | Unset = UNSET
    adaptive_profiles: list[AdaptiveProfile] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hub = self.hub.to_dict()

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        scenes = []
        for scenes_item_data in self.scenes:
            scenes_item = scenes_item_data.to_dict()
            scenes.append(scenes_item)

        rooms = []
        for rooms_item_data in self.rooms:
            rooms_item = rooms_item_data.to_dict()
            rooms.append(rooms_item)

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        users: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.users, Unset):
            users = []
            for users_item_data in self.users:
                users_item = users_item_data.to_dict()
                users.append(users_item)

        device_sets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.device_sets, Unset):
            device_sets = []
            for device_sets_item_data in self.device_sets:
                device_sets_item = device_sets_item_data.to_dict()
                device_sets.append(device_sets_item)

        music: dict[str, Any] | Unset = UNSET
        if not isinstance(self.music, Unset):
            music = self.music.to_dict()

        adaptive_profiles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.adaptive_profiles, Unset):
            adaptive_profiles = []
            for adaptive_profiles_item_data in self.adaptive_profiles:
                adaptive_profiles_item = adaptive_profiles_item_data.to_dict()
                adaptive_profiles.append(adaptive_profiles_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hub": hub,
                "devices": devices,
                "scenes": scenes,
                "rooms": rooms,
            }
        )
        if user is not UNSET:
            field_dict["user"] = user
        if users is not UNSET:
            field_dict["users"] = users
        if device_sets is not UNSET:
            field_dict["deviceSets"] = device_sets
        if music is not UNSET:
            field_dict["music"] = music
        if adaptive_profiles is not UNSET:
            field_dict["adaptiveProfiles"] = adaptive_profiles

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.adaptive_profile import AdaptiveProfile
        from ..models.device import Device
        from ..models.device_set import DeviceSet
        from ..models.hub import Hub
        from ..models.music import Music
        from ..models.room import Room
        from ..models.scene import Scene
        from ..models.user import User

        d = dict(src_dict)
        hub = Hub.from_dict(d.pop("hub"))

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = Device.from_dict(devices_item_data)

            devices.append(devices_item)

        scenes = []
        _scenes = d.pop("scenes")
        for scenes_item_data in _scenes:
            scenes_item = Scene.from_dict(scenes_item_data)

            scenes.append(scenes_item)

        rooms = []
        _rooms = d.pop("rooms")
        for rooms_item_data in _rooms:
            rooms_item = Room.from_dict(rooms_item_data)

            rooms.append(rooms_item)

        _user = d.pop("user", UNSET)
        user: User | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = User.from_dict(_user)

        _users = d.pop("users", UNSET)
        users: list[User] | Unset = UNSET
        if _users is not UNSET:
            users = []
            for users_item_data in _users:
                users_item = User.from_dict(users_item_data)

                users.append(users_item)

        _device_sets = d.pop("deviceSets", UNSET)
        device_sets: list[DeviceSet] | Unset = UNSET
        if _device_sets is not UNSET:
            device_sets = []
            for device_sets_item_data in _device_sets:
                device_sets_item = DeviceSet.from_dict(device_sets_item_data)

                device_sets.append(device_sets_item)

        _music = d.pop("music", UNSET)
        music: Music | Unset
        if isinstance(_music, Unset):
            music = UNSET
        else:
            music = Music.from_dict(_music)

        _adaptive_profiles = d.pop("adaptiveProfiles", UNSET)
        adaptive_profiles: list[AdaptiveProfile] | Unset = UNSET
        if _adaptive_profiles is not UNSET:
            adaptive_profiles = []
            for adaptive_profiles_item_data in _adaptive_profiles:
                adaptive_profiles_item = AdaptiveProfile.from_dict(
                    adaptive_profiles_item_data
                )

                adaptive_profiles.append(adaptive_profiles_item)

        home = cls(
            hub=hub,
            devices=devices,
            scenes=scenes,
            rooms=rooms,
            user=user,
            users=users,
            device_sets=device_sets,
            music=music,
            adaptive_profiles=adaptive_profiles,
        )

        home.additional_properties = d
        return home

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
