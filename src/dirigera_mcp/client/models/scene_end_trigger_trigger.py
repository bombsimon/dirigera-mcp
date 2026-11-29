from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SceneEndTriggerTrigger")


@_attrs_define
class SceneEndTriggerTrigger:
    """
    Attributes:
        duration (int | Unset): Seconds.
        time (str | Unset):
        type_ (str | Unset): `sunrise` or `sunset`.
        offset (int | Unset):
    """

    duration: int | Unset = UNSET
    time: str | Unset = UNSET
    type_: str | Unset = UNSET
    offset: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        duration = self.duration

        time = self.time

        type_ = self.type_

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if duration is not UNSET:
            field_dict["duration"] = duration
        if time is not UNSET:
            field_dict["time"] = time
        if type_ is not UNSET:
            field_dict["type"] = type_
        if offset is not UNSET:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        duration = d.pop("duration", UNSET)

        time = d.pop("time", UNSET)

        type_ = d.pop("type", UNSET)

        offset = d.pop("offset", UNSET)

        scene_end_trigger_trigger = cls(
            duration=duration,
            time=time,
            type_=type_,
            offset=offset,
        )

        scene_end_trigger_trigger.additional_properties = d
        return scene_end_trigger_trigger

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
