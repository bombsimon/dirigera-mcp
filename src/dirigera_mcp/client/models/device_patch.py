from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_attributes_patch import DeviceAttributesPatch
    from ..models.device_patch_adaptive_profile import DevicePatchAdaptiveProfile
    from ..models.device_patch_room import DevicePatchRoom


T = TypeVar("T", bound="DevicePatch")


@_attrs_define
class DevicePatch:
    """Holds `attributes`, or one of the other fields on its own. Unknown top level
    fields are ignored.

        Attributes:
            attributes (DeviceAttributesPatch | Unset): Attributes that can be changed. Send only the ones to change, and
                only those in `capabilities.canReceive`.
            room (DevicePatchRoom | Unset): Moves the device into the room with this `id`. Moving several devices at
                once is done with `PATCH /rooms/{roomId}/devices`.
            custom_icon (str | Unset): Icon in the app, such as `placement_door`.
            adaptive_profile (DevicePatchAdaptiveProfile | Unset): Makes a light follow an adaptive profile right away.
            transition_time (int | Unset): Fade duration in milliseconds, for light level, temperature and color.
                Negative values are accepted.
            period (int | Unset): Validated as a number by the hub, but what it does isn't known. It may be the identify
                period.
    """

    attributes: DeviceAttributesPatch | Unset = UNSET
    room: DevicePatchRoom | Unset = UNSET
    custom_icon: str | Unset = UNSET
    adaptive_profile: DevicePatchAdaptiveProfile | Unset = UNSET
    transition_time: int | Unset = UNSET
    period: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        room: dict[str, Any] | Unset = UNSET
        if not isinstance(self.room, Unset):
            room = self.room.to_dict()

        custom_icon = self.custom_icon

        adaptive_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.adaptive_profile, Unset):
            adaptive_profile = self.adaptive_profile.to_dict()

        transition_time = self.transition_time

        period = self.period

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if room is not UNSET:
            field_dict["room"] = room
        if custom_icon is not UNSET:
            field_dict["customIcon"] = custom_icon
        if adaptive_profile is not UNSET:
            field_dict["adaptiveProfile"] = adaptive_profile
        if transition_time is not UNSET:
            field_dict["transitionTime"] = transition_time
        if period is not UNSET:
            field_dict["period"] = period

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.device_attributes_patch import DeviceAttributesPatch
        from ..models.device_patch_adaptive_profile import DevicePatchAdaptiveProfile
        from ..models.device_patch_room import DevicePatchRoom

        d = dict(src_dict)
        _attributes = d.pop("attributes", UNSET)
        attributes: DeviceAttributesPatch | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = DeviceAttributesPatch.from_dict(_attributes)

        _room = d.pop("room", UNSET)
        room: DevicePatchRoom | Unset
        if isinstance(_room, Unset):
            room = UNSET
        else:
            room = DevicePatchRoom.from_dict(_room)

        custom_icon = d.pop("customIcon", UNSET)

        _adaptive_profile = d.pop("adaptiveProfile", UNSET)
        adaptive_profile: DevicePatchAdaptiveProfile | Unset
        if isinstance(_adaptive_profile, Unset):
            adaptive_profile = UNSET
        else:
            adaptive_profile = DevicePatchAdaptiveProfile.from_dict(_adaptive_profile)

        transition_time = d.pop("transitionTime", UNSET)

        period = d.pop("period", UNSET)

        device_patch = cls(
            attributes=attributes,
            room=room,
            custom_icon=custom_icon,
            adaptive_profile=adaptive_profile,
            transition_time=transition_time,
            period=period,
        )

        device_patch.additional_properties = d
        return device_patch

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
