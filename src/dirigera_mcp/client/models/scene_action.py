from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_attributes_patch import DeviceAttributesPatch


T = TypeVar("T", bound="SceneAction")


@_attrs_define
class SceneAction:
    """
    Attributes:
        type_ (str): Known values: `device`, `deviceSet`.
        attributes (DeviceAttributesPatch): Attributes that can be changed. Send only the ones to change, and only those
            in `capabilities.canReceive`.
        id (str | Unset): Target device id.
        enabled (bool | Unset):
        device_id (str | Unset): Target device id, an alternative to `id`.
    """

    type_: str
    attributes: DeviceAttributesPatch
    id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    device_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        attributes = self.attributes.to_dict()

        id = self.id

        enabled = self.enabled

        device_id = self.device_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "attributes": attributes,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if device_id is not UNSET:
            field_dict["deviceId"] = device_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.device_attributes_patch import DeviceAttributesPatch

        d = dict(src_dict)
        type_ = d.pop("type")

        attributes = DeviceAttributesPatch.from_dict(d.pop("attributes"))

        id = d.pop("id", UNSET)

        enabled = d.pop("enabled", UNSET)

        device_id = d.pop("deviceId", UNSET)

        scene_action = cls(
            type_=type_,
            attributes=attributes,
            id=id,
            enabled=enabled,
            device_id=device_id,
        )

        scene_action.additional_properties = d
        return scene_action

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
