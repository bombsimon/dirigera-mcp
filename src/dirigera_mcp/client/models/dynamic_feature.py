from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DynamicFeature")


@_attrs_define
class DynamicFeature:
    """
    Attributes:
        type_ (str):
        enabled (bool):
        feature_version (str | Unset):
    """

    type_: str
    enabled: bool
    feature_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        enabled = self.enabled

        feature_version = self.feature_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "enabled": enabled,
            }
        )
        if feature_version is not UNSET:
            field_dict["featureVersion"] = feature_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        enabled = d.pop("enabled")

        feature_version = d.pop("featureVersion", UNSET)

        dynamic_feature = cls(
            type_=type_,
            enabled=enabled,
            feature_version=feature_version,
        )

        dynamic_feature.additional_properties = d
        return dynamic_feature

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
