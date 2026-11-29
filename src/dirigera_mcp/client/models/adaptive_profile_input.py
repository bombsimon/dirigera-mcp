from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry


T = TypeVar("T", bound="AdaptiveProfileInput")


@_attrs_define
class AdaptiveProfileInput:
    """Nothing is required. Unknown fields are ignored. When updating, a missing
    `name` keeps the current one, but a missing `adaptiveSchedule` empties the
    schedule.

        Attributes:
            id (UUID | Unset): Only used when creating. Creating with an existing id replaces that profile.
            name (str | Unset):
            adaptive_schedule (list[AdaptiveScheduleEntry] | Unset):
    """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    adaptive_schedule: list[AdaptiveScheduleEntry] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        adaptive_schedule: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.adaptive_schedule, Unset):
            adaptive_schedule = []
            for adaptive_schedule_item_data in self.adaptive_schedule:
                adaptive_schedule_item = adaptive_schedule_item_data.to_dict()
                adaptive_schedule.append(adaptive_schedule_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if adaptive_schedule is not UNSET:
            field_dict["adaptiveSchedule"] = adaptive_schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        _adaptive_schedule = d.pop("adaptiveSchedule", UNSET)
        adaptive_schedule: list[AdaptiveScheduleEntry] | Unset = UNSET
        if _adaptive_schedule is not UNSET:
            adaptive_schedule = []
            for adaptive_schedule_item_data in _adaptive_schedule:
                adaptive_schedule_item = AdaptiveScheduleEntry.from_dict(
                    adaptive_schedule_item_data
                )

                adaptive_schedule.append(adaptive_schedule_item)

        adaptive_profile_input = cls(
            id=id,
            name=name,
            adaptive_schedule=adaptive_schedule,
        )

        adaptive_profile_input.additional_properties = d
        return adaptive_profile_input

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
