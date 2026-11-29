from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SceneTriggerConditionDelay")


@_attrs_define
class SceneTriggerConditionDelay:
    """Waits before the trigger fires. `schedule` starts a timer of `duration`
    seconds, and a second trigger with `cancel` stops it, which gives "still
    open after 15 minutes".

        Attributes:
            type_ (str): Known values: `schedule`, `cancel`.
            duration (int | Unset): Seconds, for `schedule`.
    """

    type_: str
    duration: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        duration = self.duration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if duration is not UNSET:
            field_dict["duration"] = duration

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        duration = d.pop("duration", UNSET)

        scene_trigger_condition_delay = cls(
            type_=type_,
            duration=duration,
        )

        scene_trigger_condition_delay.additional_properties = d
        return scene_trigger_condition_delay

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
