from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Capabilities")


@_attrs_define
class Capabilities:
    """Attributes the device reports (`canSend`) and accepts (`canReceive`). Known
    values include `blindsState`, `childLock`, `colorHue`, `colorSaturation`,
    `colorTemperature`, `controlModeLight`, `controlModeSpeaker`, `coordinates`,
    `countryCode`, `customName`, `isOn`, `lightLevel`, `logLevel`,
    `permittingJoin`, `statusLight`, `time`, `timezone`, `userConsents`,
    `windowOpen`.

        Attributes:
            can_send (list[str]):
            can_receive (list[str]):
    """

    can_send: list[str]
    can_receive: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_send = self.can_send

        can_receive = self.can_receive

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "canSend": can_send,
                "canReceive": can_receive,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        can_send = cast(list[str], d.pop("canSend"))

        can_receive = cast(list[str], d.pop("canReceive"))

        capabilities = cls(
            can_send=can_send,
            can_receive=can_receive,
        )

        capabilities.additional_properties = d
        return capabilities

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
