from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetConfigResponse200")


@_attrs_define
class GetConfigResponse200:
    """
    Attributes:
        remote_api_endpoint (str | Unset):
        remote_ws_endpoint (str | Unset):
        remote_token_endpoint (str | Unset):
    """

    remote_api_endpoint: str | Unset = UNSET
    remote_ws_endpoint: str | Unset = UNSET
    remote_token_endpoint: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        remote_api_endpoint = self.remote_api_endpoint

        remote_ws_endpoint = self.remote_ws_endpoint

        remote_token_endpoint = self.remote_token_endpoint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if remote_api_endpoint is not UNSET:
            field_dict["remoteApiEndpoint"] = remote_api_endpoint
        if remote_ws_endpoint is not UNSET:
            field_dict["remoteWsEndpoint"] = remote_ws_endpoint
        if remote_token_endpoint is not UNSET:
            field_dict["remoteTokenEndpoint"] = remote_token_endpoint

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        remote_api_endpoint = d.pop("remoteApiEndpoint", UNSET)

        remote_ws_endpoint = d.pop("remoteWsEndpoint", UNSET)

        remote_token_endpoint = d.pop("remoteTokenEndpoint", UNSET)

        get_config_response_200 = cls(
            remote_api_endpoint=remote_api_endpoint,
            remote_ws_endpoint=remote_ws_endpoint,
            remote_token_endpoint=remote_token_endpoint,
        )

        get_config_response_200.additional_properties = d
        return get_config_response_200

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
