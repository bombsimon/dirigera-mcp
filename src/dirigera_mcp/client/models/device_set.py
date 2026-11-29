from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceSet")


@_attrs_define
class DeviceSet:
    """
    Attributes:
        id (UUID):
        name (str):
        icon (str | Unset): Known values: `lighting_ached_lamp`, `lighting_chandelier`,
            `lighting_cone_pendant`, `lighting_desk_lamp`, `lighting_electronic_circle`,
            `lighting_fan`, `lighting_floor_lamp`, `lighting_led_strip`,
            `lighting_nightstand_light`, `lighting_pendant_light`,
            `lighting_spot_chandelier`, `lighting_table_lamp`, `lighting_wall_lamp`.
    """

    id: UUID
    name: str
    icon: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        icon = self.icon

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if icon is not UNSET:
            field_dict["icon"] = icon

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        icon = d.pop("icon", UNSET)

        device_set = cls(
            id=id,
            name=name,
            icon=icon,
        )

        device_set.additional_properties = d
        return device_set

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
