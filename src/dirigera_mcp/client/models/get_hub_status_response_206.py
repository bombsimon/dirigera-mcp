from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_hub_status_response_206_attributes import (
        GetHubStatusResponse206Attributes,
    )


T = TypeVar("T", bound="GetHubStatusResponse206")


@_attrs_define
class GetHubStatusResponse206:
    """
    Attributes:
        attributes (GetHubStatusResponse206Attributes):
        api_version (str):
    """

    attributes: GetHubStatusResponse206Attributes
    api_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attributes = self.attributes.to_dict()

        api_version = self.api_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attributes": attributes,
                "apiVersion": api_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_hub_status_response_206_attributes import (
            GetHubStatusResponse206Attributes,
        )

        d = dict(src_dict)
        attributes = GetHubStatusResponse206Attributes.from_dict(d.pop("attributes"))

        api_version = d.pop("apiVersion")

        get_hub_status_response_206 = cls(
            attributes=attributes,
            api_version=api_version,
        )

        get_hub_status_response_206.additional_properties = d
        return get_hub_status_response_206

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
