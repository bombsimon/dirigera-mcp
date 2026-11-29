from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LightState")


@_attrs_define
class LightState:
    """
    Attributes:
        is_on (bool | Unset):
        light_level (int | Unset):
        color_temperature (int | Unset): Kelvin. Values outside a light's own range are accepted, such as `1000`
            for the warmest setting.
    """

    is_on: bool | Unset = UNSET
    light_level: int | Unset = UNSET
    color_temperature: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_on = self.is_on

        light_level = self.light_level

        color_temperature = self.color_temperature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_on is not UNSET:
            field_dict["isOn"] = is_on
        if light_level is not UNSET:
            field_dict["lightLevel"] = light_level
        if color_temperature is not UNSET:
            field_dict["colorTemperature"] = color_temperature

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_on = d.pop("isOn", UNSET)

        light_level = d.pop("lightLevel", UNSET)

        color_temperature = d.pop("colorTemperature", UNSET)

        light_state = cls(
            is_on=is_on,
            light_level=light_level,
            color_temperature=color_temperature,
        )

        light_state.additional_properties = d
        return light_state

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
