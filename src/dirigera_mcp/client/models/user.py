from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="User")


@_attrs_define
class User:
    """
    Attributes:
        uid (str):
        name (str): For API clients this is the `name` sent when pairing.
        audience (str | Unset):
        email (str | Unset):
        created_timestamp (datetime.datetime | Unset):
        verified_uid (str | Unset):
        role (str | Unset): Known values: `host`, `home_member`.
        remote_user (int | Unset):
    """

    uid: str
    name: str
    audience: str | Unset = UNSET
    email: str | Unset = UNSET
    created_timestamp: datetime.datetime | Unset = UNSET
    verified_uid: str | Unset = UNSET
    role: str | Unset = UNSET
    remote_user: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uid = self.uid

        name = self.name

        audience = self.audience

        email = self.email

        created_timestamp: str | Unset = UNSET
        if not isinstance(self.created_timestamp, Unset):
            created_timestamp = self.created_timestamp.isoformat()

        verified_uid = self.verified_uid

        role = self.role

        remote_user = self.remote_user

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uid": uid,
                "name": name,
            }
        )
        if audience is not UNSET:
            field_dict["audience"] = audience
        if email is not UNSET:
            field_dict["email"] = email
        if created_timestamp is not UNSET:
            field_dict["createdTimestamp"] = created_timestamp
        if verified_uid is not UNSET:
            field_dict["verifiedUid"] = verified_uid
        if role is not UNSET:
            field_dict["role"] = role
        if remote_user is not UNSET:
            field_dict["remoteUser"] = remote_user

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        uid = d.pop("uid")

        name = d.pop("name")

        audience = d.pop("audience", UNSET)

        email = d.pop("email", UNSET)

        _created_timestamp = d.pop("createdTimestamp", UNSET)
        created_timestamp: datetime.datetime | Unset
        if isinstance(_created_timestamp, Unset):
            created_timestamp = UNSET
        else:
            created_timestamp = datetime.datetime.fromisoformat(_created_timestamp)

        verified_uid = d.pop("verifiedUid", UNSET)

        role = d.pop("role", UNSET)

        remote_user = d.pop("remoteUser", UNSET)

        user = cls(
            uid=uid,
            name=name,
            audience=audience,
            email=email,
            created_timestamp=created_timestamp,
            verified_uid=verified_uid,
            role=role,
            remote_user=remote_user,
        )

        user.additional_properties = d
        return user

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
