from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MatterBridgeStatus")


@_attrs_define
class MatterBridgeStatus:
    """
    Attributes:
        integration_paired (bool | Unset):
        integration_pairing_allowed (bool | Unset):
        provisioned (bool | Unset):
        integration_pairing_payload (str | Unset): Setup QR payload. A secret.
        integration_manual_pairing_code (str | Unset): Manual setup code. A secret.
    """

    integration_paired: bool | Unset = UNSET
    integration_pairing_allowed: bool | Unset = UNSET
    provisioned: bool | Unset = UNSET
    integration_pairing_payload: str | Unset = UNSET
    integration_manual_pairing_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        integration_paired = self.integration_paired

        integration_pairing_allowed = self.integration_pairing_allowed

        provisioned = self.provisioned

        integration_pairing_payload = self.integration_pairing_payload

        integration_manual_pairing_code = self.integration_manual_pairing_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if integration_paired is not UNSET:
            field_dict["integrationPaired"] = integration_paired
        if integration_pairing_allowed is not UNSET:
            field_dict["integrationPairingAllowed"] = integration_pairing_allowed
        if provisioned is not UNSET:
            field_dict["provisioned"] = provisioned
        if integration_pairing_payload is not UNSET:
            field_dict["integrationPairingPayload"] = integration_pairing_payload
        if integration_manual_pairing_code is not UNSET:
            field_dict["integrationManualPairingCode"] = integration_manual_pairing_code

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        integration_paired = d.pop("integrationPaired", UNSET)

        integration_pairing_allowed = d.pop("integrationPairingAllowed", UNSET)

        provisioned = d.pop("provisioned", UNSET)

        integration_pairing_payload = d.pop("integrationPairingPayload", UNSET)

        integration_manual_pairing_code = d.pop("integrationManualPairingCode", UNSET)

        matter_bridge_status = cls(
            integration_paired=integration_paired,
            integration_pairing_allowed=integration_pairing_allowed,
            provisioned=provisioned,
            integration_pairing_payload=integration_pairing_payload,
            integration_manual_pairing_code=integration_manual_pairing_code,
        )

        matter_bridge_status.additional_properties = d
        return matter_bridge_status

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
