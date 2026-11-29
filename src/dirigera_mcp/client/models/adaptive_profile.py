from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry


T = TypeVar("T", bound="AdaptiveProfile")


@_attrs_define
class AdaptiveProfile:
    """The hub stores a profile without `name` if none was given.

    Attributes:
        id (str):
        adaptive_schedule (list[AdaptiveScheduleEntry]):
        name (str | Unset):
    """

    id: str
    adaptive_schedule: list[AdaptiveScheduleEntry]
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        adaptive_schedule = []
        for adaptive_schedule_item_data in self.adaptive_schedule:
            adaptive_schedule_item = adaptive_schedule_item_data.to_dict()
            adaptive_schedule.append(adaptive_schedule_item)

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "adaptiveSchedule": adaptive_schedule,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry

        d = dict(src_dict)
        id = d.pop("id")

        adaptive_schedule = []
        _adaptive_schedule = d.pop("adaptiveSchedule")
        for adaptive_schedule_item_data in _adaptive_schedule:
            adaptive_schedule_item = AdaptiveScheduleEntry.from_dict(
                adaptive_schedule_item_data
            )

            adaptive_schedule.append(adaptive_schedule_item)

        name = d.pop("name", UNSET)

        adaptive_profile = cls(
            id=id,
            adaptive_schedule=adaptive_schedule,
            name=name,
        )

        adaptive_profile.additional_properties = d
        return adaptive_profile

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
