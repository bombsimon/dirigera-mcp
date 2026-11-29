from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetThreadNetworkResponse200")


@_attrs_define
class GetThreadNetworkResponse200:
    """
    Attributes:
        border_agent_id (str | Unset):
        operational_data_set (str | Unset): Active operational dataset as hex encoded TLVs.
        extended_address (str | Unset):
        configured (bool | Unset):
        thread_state (str | Unset): Known values: `threadConnected`.
        thread_joining_state (str | Unset): Known values: `idle`.
        nat_64_enabled (bool | Unset):
    """

    border_agent_id: str | Unset = UNSET
    operational_data_set: str | Unset = UNSET
    extended_address: str | Unset = UNSET
    configured: bool | Unset = UNSET
    thread_state: str | Unset = UNSET
    thread_joining_state: str | Unset = UNSET
    nat_64_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        border_agent_id = self.border_agent_id

        operational_data_set = self.operational_data_set

        extended_address = self.extended_address

        configured = self.configured

        thread_state = self.thread_state

        thread_joining_state = self.thread_joining_state

        nat_64_enabled = self.nat_64_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if border_agent_id is not UNSET:
            field_dict["borderAgentID"] = border_agent_id
        if operational_data_set is not UNSET:
            field_dict["operationalDataSet"] = operational_data_set
        if extended_address is not UNSET:
            field_dict["extendedAddress"] = extended_address
        if configured is not UNSET:
            field_dict["configured"] = configured
        if thread_state is not UNSET:
            field_dict["threadState"] = thread_state
        if thread_joining_state is not UNSET:
            field_dict["threadJoiningState"] = thread_joining_state
        if nat_64_enabled is not UNSET:
            field_dict["nat64Enabled"] = nat_64_enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        border_agent_id = d.pop("borderAgentID", UNSET)

        operational_data_set = d.pop("operationalDataSet", UNSET)

        extended_address = d.pop("extendedAddress", UNSET)

        configured = d.pop("configured", UNSET)

        thread_state = d.pop("threadState", UNSET)

        thread_joining_state = d.pop("threadJoiningState", UNSET)

        nat_64_enabled = d.pop("nat64Enabled", UNSET)

        get_thread_network_response_200 = cls(
            border_agent_id=border_agent_id,
            operational_data_set=operational_data_set,
            extended_address=extended_address,
            configured=configured,
            thread_state=thread_state,
            thread_joining_state=thread_joining_state,
            nat_64_enabled=nat_64_enabled,
        )

        get_thread_network_response_200.additional_properties = d
        return get_thread_network_response_200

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
