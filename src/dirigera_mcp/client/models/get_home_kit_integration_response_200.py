from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetHomeKitIntegrationResponse200")


@_attrs_define
class GetHomeKitIntegrationResponse200:
    """
    Attributes:
        integration_paired (bool | Unset):
        integration_pairing_allowed (bool | Unset):
    """

    integration_paired: bool | Unset = UNSET
    integration_pairing_allowed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        integration_paired = self.integration_paired

        integration_pairing_allowed = self.integration_pairing_allowed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if integration_paired is not UNSET:
            field_dict["integrationPaired"] = integration_paired
        if integration_pairing_allowed is not UNSET:
            field_dict["integrationPairingAllowed"] = integration_pairing_allowed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        integration_paired = d.pop("integrationPaired", UNSET)

        integration_pairing_allowed = d.pop("integrationPairingAllowed", UNSET)

        get_home_kit_integration_response_200 = cls(
            integration_paired=integration_paired,
            integration_pairing_allowed=integration_pairing_allowed,
        )

        get_home_kit_integration_response_200.additional_properties = d
        return get_home_kit_integration_response_200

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
