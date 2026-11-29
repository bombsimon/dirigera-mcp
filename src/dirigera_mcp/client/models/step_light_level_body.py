from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StepLightLevelBody")


@_attrs_define
class StepLightLevelBody:
    """
    Attributes:
        type_ (str): Known values: `lightLevel`.
        step_size (int): Percentage points to step, negative to step down.
        transition_time (int | Unset): Transition time in milliseconds.
    """

    type_: str
    step_size: int
    transition_time: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        step_size = self.step_size

        transition_time = self.transition_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "stepSize": step_size,
            }
        )
        if transition_time is not UNSET:
            field_dict["transitionTime"] = transition_time

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        step_size = d.pop("stepSize")

        transition_time = d.pop("transitionTime", UNSET)

        step_light_level_body = cls(
            type_=type_,
            step_size=step_size,
            transition_time=transition_time,
        )

        step_light_level_body.additional_properties = d
        return step_light_level_body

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
