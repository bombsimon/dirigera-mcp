from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigureDeviceSetBody")


@_attrs_define
class ConfigureDeviceSetBody:
    """
    Attributes:
        device_ids (list[str]):
        room_id (str | Unset): Also moves every device in `deviceIds` into this room.
        remote_link_ids (list[str] | Unset): Remotes that should control the set.
    """

    device_ids: list[str]
    room_id: str | Unset = UNSET
    remote_link_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_ids = self.device_ids

        room_id = self.room_id

        remote_link_ids: list[str] | Unset = UNSET
        if not isinstance(self.remote_link_ids, Unset):
            remote_link_ids = self.remote_link_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceIds": device_ids,
            }
        )
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if remote_link_ids is not UNSET:
            field_dict["remoteLinkIds"] = remote_link_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        device_ids = cast(list[str], d.pop("deviceIds"))

        room_id = d.pop("roomId", UNSET)

        remote_link_ids = cast(list[str], d.pop("remoteLinkIds", UNSET))

        configure_device_set_body = cls(
            device_ids=device_ids,
            room_id=room_id,
            remote_link_ids=remote_link_ids,
        )

        configure_device_set_body.additional_properties = d
        return configure_device_set_body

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
