from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceOnBehavior")


@_attrs_define
class DeviceOnBehavior:
    """What a light does when turned on. The hub doesn't check that `profileId`
    exists, and deleting a profile leaves lights pointing at it.

        Attributes:
            behavior (str | Unset): Known values: `lastValue`, `adaptiveProfile`.
            profile_id (str | Unset): Adaptive profile id. Only sent when `behavior` is `adaptiveProfile`.
    """

    behavior: str | Unset = UNSET
    profile_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        behavior = self.behavior

        profile_id = self.profile_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if behavior is not UNSET:
            field_dict["behavior"] = behavior
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        behavior = d.pop("behavior", UNSET)

        profile_id = d.pop("profileId", UNSET)

        device_on_behavior = cls(
            behavior=behavior,
            profile_id=profile_id,
        )

        device_on_behavior.additional_properties = d
        return device_on_behavior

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
