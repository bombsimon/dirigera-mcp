from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sensor_config_schedule import SensorConfigSchedule


T = TypeVar("T", bound="SensorConfig")


@_attrs_define
class SensorConfig:
    """When a motion or occupancy sensor turns its lights on, and for how long. A
    patch can send any subset, the hub keeps the rest.

        Attributes:
            schedule_on (bool | Unset): `false` reacts all day, `true` only within `schedule`.
            on_duration (int | Unset): Seconds the lights stay on after the last motion.
            schedule (SensorConfigSchedule | Unset):
    """

    schedule_on: bool | Unset = UNSET
    on_duration: int | Unset = UNSET
    schedule: SensorConfigSchedule | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schedule_on = self.schedule_on

        on_duration = self.on_duration

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if schedule_on is not UNSET:
            field_dict["scheduleOn"] = schedule_on
        if on_duration is not UNSET:
            field_dict["onDuration"] = on_duration
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sensor_config_schedule import SensorConfigSchedule

        d = dict(src_dict)
        schedule_on = d.pop("scheduleOn", UNSET)

        on_duration = d.pop("onDuration", UNSET)

        _schedule = d.pop("schedule", UNSET)
        schedule: SensorConfigSchedule | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = SensorConfigSchedule.from_dict(_schedule)

        sensor_config = cls(
            schedule_on=schedule_on,
            on_duration=on_duration,
            schedule=schedule,
        )

        sensor_config.additional_properties = d
        return sensor_config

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
