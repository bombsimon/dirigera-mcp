from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schedule_condition import ScheduleCondition


T = TypeVar("T", bound="SensorConfigSchedule")


@_attrs_define
class SensorConfigSchedule:
    """
    Attributes:
        on_condition (ScheduleCondition | Unset):
        off_condition (ScheduleCondition | Unset):
    """

    on_condition: ScheduleCondition | Unset = UNSET
    off_condition: ScheduleCondition | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        on_condition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.on_condition, Unset):
            on_condition = self.on_condition.to_dict()

        off_condition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.off_condition, Unset):
            off_condition = self.off_condition.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if on_condition is not UNSET:
            field_dict["onCondition"] = on_condition
        if off_condition is not UNSET:
            field_dict["offCondition"] = off_condition

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.schedule_condition import ScheduleCondition

        d = dict(src_dict)
        _on_condition = d.pop("onCondition", UNSET)
        on_condition: ScheduleCondition | Unset
        if isinstance(_on_condition, Unset):
            on_condition = UNSET
        else:
            on_condition = ScheduleCondition.from_dict(_on_condition)

        _off_condition = d.pop("offCondition", UNSET)
        off_condition: ScheduleCondition | Unset
        if isinstance(_off_condition, Unset):
            off_condition = UNSET
        else:
            off_condition = ScheduleCondition.from_dict(_off_condition)

        sensor_config_schedule = cls(
            on_condition=on_condition,
            off_condition=off_condition,
        )

        sensor_config_schedule.additional_properties = d
        return sensor_config_schedule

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
