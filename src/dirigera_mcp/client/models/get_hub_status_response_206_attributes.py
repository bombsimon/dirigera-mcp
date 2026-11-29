from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetHubStatusResponse206Attributes")


@_attrs_define
class GetHubStatusResponse206Attributes:
    """
    Attributes:
        custom_name (str | Unset):
        firmware_version (str | Unset):
    """

    custom_name: str | Unset = UNSET
    firmware_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        custom_name = self.custom_name

        firmware_version = self.firmware_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if custom_name is not UNSET:
            field_dict["customName"] = custom_name
        if firmware_version is not UNSET:
            field_dict["firmwareVersion"] = firmware_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        custom_name = d.pop("customName", UNSET)

        firmware_version = d.pop("firmwareVersion", UNSET)

        get_hub_status_response_206_attributes = cls(
            custom_name=custom_name,
            firmware_version=firmware_version,
        )

        get_hub_status_response_206_attributes.additional_properties = d
        return get_hub_status_response_206_attributes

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
