from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceAttributesPlaybackModes")


@_attrs_define
class DeviceAttributesPlaybackModes:
    """
    Attributes:
        crossfade (bool | Unset):
        repeat (str | Unset):
        shuffle (bool | Unset):
    """

    crossfade: bool | Unset = UNSET
    repeat: str | Unset = UNSET
    shuffle: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        crossfade = self.crossfade

        repeat = self.repeat

        shuffle = self.shuffle

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if crossfade is not UNSET:
            field_dict["crossfade"] = crossfade
        if repeat is not UNSET:
            field_dict["repeat"] = repeat
        if shuffle is not UNSET:
            field_dict["shuffle"] = shuffle

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        crossfade = d.pop("crossfade", UNSET)

        repeat = d.pop("repeat", UNSET)

        shuffle = d.pop("shuffle", UNSET)

        device_attributes_playback_modes = cls(
            crossfade=crossfade,
            repeat=repeat,
            shuffle=shuffle,
        )

        device_attributes_playback_modes.additional_properties = d
        return device_attributes_playback_modes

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
