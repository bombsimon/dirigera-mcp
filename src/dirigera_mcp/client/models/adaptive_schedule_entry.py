from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdaptiveScheduleEntry")


@_attrs_define
class AdaptiveScheduleEntry:
    """The light holds these values from `startTime` until the next entry.

    Attributes:
        start_time (str): `HH:MM`, with a two digit hour.
        light_level (int | Unset):
        color_temperature (int | Unset): Kelvin. Not range checked. The default profile uses values from `1000`
            to `8000`, beyond what lights support.
    """

    start_time: str
    light_level: int | Unset = UNSET
    color_temperature: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start_time = self.start_time

        light_level = self.light_level

        color_temperature = self.color_temperature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "startTime": start_time,
            }
        )
        if light_level is not UNSET:
            field_dict["lightLevel"] = light_level
        if color_temperature is not UNSET:
            field_dict["colorTemperature"] = color_temperature

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start_time = d.pop("startTime")

        light_level = d.pop("lightLevel", UNSET)

        color_temperature = d.pop("colorTemperature", UNSET)

        adaptive_schedule_entry = cls(
            start_time=start_time,
            light_level=light_level,
            color_temperature=color_temperature,
        )

        adaptive_schedule_entry.additional_properties = d
        return adaptive_schedule_entry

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
